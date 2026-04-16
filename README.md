# AI Resume Analyzer

An intelligent resume analysis tool that uses AI and NLP to match resumes against job descriptions using ATS (Applicant Tracking System) scoring.

## Features

- **PDF Resume Parsing**: Extract text and metadata from PDF resumes
- **NLP Processing**: Extract entities, skills, and embeddings using spaCy and Sentence Transformers
- **Job Matching**: Calculate similarity between resume and job description using cosine similarity
- **ATS Scoring**: Weighted scoring system for resume evaluation
- **Web Dashboard**: User-friendly interface to upload resumes and get analysis results
- **MongoDB Integration**: Store resumes, job postings, and analysis results

## Project Structure

```
ai-resume-analyzer/
├── backend/                 # Flask backend API
│   ├── .env               # Environment variables
│   ├── app.py             # Flask application entry point
│   ├── requirements.txt    # Python dependencies
│   ├── core/
│   │   ├── parser.py      # PDF extraction
│   │   ├── nlp.py         # NLP processing
│   │   ├── matcher.py     # Job matching logic
│   │   └── scorer.py      # ATS scoring
│   └── models/
│       └── database.py    # MongoDB schemas & connection
│
├── frontend/              # React frontend
│   ├── package.json      # Node dependencies
│   ├── public/           # Static files
│   └── src/
│       ├── components/   # React components
│       ├── App.js        # Main app component
│       └── index.js      # Entry point
│
└── README.md            # This file
```

## Prerequisites

- Python 3.8+
- Node.js 14+
- MongoDB 4.4+

## Backend Setup

1. **Create virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   ```

2. **Activate virtual environment:**
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

4. **Configure environment variables:**
   Create/update `.env` file:
   ```
   MONGODB_URI=mongodb://localhost:27017/resume_analyzer
   FLASK_ENV=development
   FLASK_DEBUG=True
   PDF_UPLOAD_FOLDER=./uploads
   MAX_FILE_SIZE=10485760
   ```

5. **Run Flask server:**
   ```bash
   python app.py
   ```

Server will run on `http://localhost:5000`

## Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start React development server:**
   ```bash
   npm start
   ```

Application will open on `http://localhost:3000`

## MongoDB Setup

1. **Install MongoDB** (download from [mongodb.com](https://www.mongodb.com/try/download/community))

2. **Start MongoDB service:**
   - Windows: `mongod`
   - Linux/Mac: `brew services start mongodb-community`

3. **Verify connection:**
   ```bash
   mongosh
   ```

## API Endpoints

### Health Check
- **GET** `/health` - Check API status

### Resume Operations
- **POST** `/upload` - Upload and parse resume
- **POST** `/analyze` - Analyze resume against job description

## Core Modules

### `parser.py`
- Extracts text from PDF resumes
- Parses metadata and document structure
- Handles section extraction

### `nlp.py`
- Named entity recognition (PERSON, ORG, GPE, DATE)
- Skill extraction and classification
- Text embedding generation using Sentence Transformers

### `matcher.py`
- Cosine similarity calculation
- Keyword matching and extraction
- Resume-to-job-description matching

### `scorer.py`
- Weighted ATS scoring system
- Score component breakdown
- Scoring feedback and recommendations

### `database.py`
- MongoDB connection management (Singleton pattern)
- Resume, JobPosting, and AnalysisResult schemas
- CRUD operations for all collections

## Scoring Components

The ATS score is calculated using three weighted components:

1. **Similarity Score (40%)**: Cosine similarity between resume and job embeddings
2. **Keyword Match (35%)**: Percentage of job keywords found in resume
3. **Skill Score (25%)**: Count of identified skills relative to baseline

Final score: 0-100

## Development

### Backend
- Framework: Flask
- Database: MongoDB
- NLP: spaCy, Sentence Transformers
- Document Processing: PyPDF2

### Frontend
- Framework: React
- Visualization: Chart.js & react-chartjs-2
- HTTP Client: Axios
- Styling: CSS3

## Future Enhancements

- [ ] Advanced skill taxonomy integration
- [ ] Real-time resume validation
- [ ] Bulk resume analysis
- [ ] Resume recommendation system
- [ ] Performance analytics dashboard
- [ ] Export results to PDF
- [ ] Integration with job boards
- [ ] Multi-language support

## Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB service is running
- Check `MONGODB_URI` in `.env`

### spaCy Model Error
- Run: `python -m spacy download en_core_web_sm`

### CORS Issues
- Check Flask-CORS configuration in `app.py`
- Verify frontend URL in CORS settings

### PDF Upload Error
- Check file size limit in `.env`
- Verify PDF is valid and readable

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please contact the development team or open an issue in the repository.
