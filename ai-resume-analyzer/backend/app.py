from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import tempfile
from werkzeug.utils import secure_filename

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = int(os.getenv('MAX_FILE_SIZE', 10485760))
app.config['UPLOAD_FOLDER'] = os.getenv('PDF_UPLOAD_FOLDER', './uploads')

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Import routes
from core.parser import parse_pdf
from core.nlp import process_resume, get_embeddings
from core.matcher import match_job_description
from core.scorer import score_resume, get_score_feedback

# Store resume data in session (in production, use database)
resume_storage = {}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'}), 200

@app.route('/upload', methods=['POST'])
def upload_resume():
    """Upload and analyze a resume"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save file to temporary location
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse PDF
        pdf_data = parse_pdf(filepath)
        resume_text = pdf_data.get('text', '')
        
        if not resume_text:
            return jsonify({'error': 'Could not extract text from PDF'}), 400
        
        # Process resume with NLP
        resume_data = process_resume(resume_text)
        
        # Store in session for later use
        session_id = filename.replace('.pdf', '')
        resume_storage[session_id] = {
            'filename': filename,
            'resume_data': resume_data,
            'filepath': filepath
        }
        
        return jsonify({
            'message': 'Resume uploaded successfully',
            'session_id': session_id,
            'skills_found': resume_data.get('skills', []),
            'entities': resume_data.get('entities', {})
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Error uploading resume: {str(e)}'}), 500

@app.route('/analyze', methods=['POST'])
def analyze_resume():
    """Analyze resume against job description"""
    try:
        data = request.get_json()
        
        if not data or 'resume_text' not in data or 'job_description' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        resume_text = data.get('resume_text', '').strip()
        job_description = data.get('job_description', '').strip()
        
        if not resume_text or not job_description:
            return jsonify({'error': 'Resume text and job description cannot be empty'}), 400
        
        # If resume_text is a filename, try to get from storage
        resume_data = None
        if resume_text in resume_storage:
            resume_data = resume_storage[resume_text].get('resume_data')
        else:
            # Process the text directly
            resume_data = process_resume(resume_text)
        
        if not resume_data:
            return jsonify({'error': 'Could not process resume'}), 500
        
        # Generate embeddings for job description
        job_embedding = get_embeddings(job_description)
        
        # Match and score
        matching_results = match_job_description(resume_data, job_description, job_embedding)
        scoring_results = score_resume(matching_results, resume_data)
        feedback = get_score_feedback(scoring_results['ats_score'])
        
        # Combine all results
        result = {
            **scoring_results,
            **feedback,
            'matching_details': {
                'similarity_score': matching_results['similarity_score'],
                'matching_keywords': matching_results['matching_keywords'],
                'total_job_keywords': matching_results['total_job_keywords'],
                'candidate_skills': matching_results['candidate_skills'][:10]  # Top 10 skills
            }
        }
        
        return jsonify(result), 200
        
    except Exception as e:
        print(f"Analysis error: {str(e)}")
        return jsonify({'error': f'Error analyzing resume: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

