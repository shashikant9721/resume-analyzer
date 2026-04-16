"""
Job Description Matcher
Calculates similarity between resume and job description using cosine similarity
"""

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def calculate_cosine_similarity(resume_embedding, job_embedding):
    """
    Calculate cosine similarity between resume and job description
    
    Args:
        resume_embedding: Resume embedding vector
        job_embedding: Job description embedding vector
        
    Returns:
        float: Similarity score (0-1)
    """
    resume_vec = np.array(resume_embedding).reshape(1, -1)
    job_vec = np.array(job_embedding).reshape(1, -1)
    
    similarity = cosine_similarity(resume_vec, job_vec)[0][0]
    return float(similarity)

def extract_keywords(text):
    """
    Extract important keywords from text
    
    Args:
        text: Text to extract keywords from
        
    Returns:
        list: Important keywords
    """
    # Import spacy for keyword extraction
    import spacy
    try:
        nlp = spacy.load('en_core_web_sm')
    except:
        return []
    
    text_lower = text.lower()
    doc = nlp(text)
    
    # Extract noun phrases and key terms
    keywords = set()
    
    # Extract noun chunks (key phrases) - these are important
    for noun_chunk in doc.noun_chunks:
        chunk_text = noun_chunk.text.lower().strip()
        if len(chunk_text) > 2 and len(chunk_text.split()) <= 4:
            keywords.add(chunk_text)
    
    # Extract nouns and proper nouns
    for token in doc:
        if token.pos_ in ['NOUN', 'PROPN'] and len(token.text) > 2:
            keywords.add(token.text.lower())
    
    # Extract words after common job requirement patterns
    requirement_patterns = ['require', 'need', 'experience', 'skill', 'ability', 'proficiency', 'knowledge']
    for pattern in requirement_patterns:
        if pattern in text_lower:
            idx = text_lower.find(pattern)
            # Get context around the pattern
            context = text_lower[idx:min(idx+200, len(text_lower))]
            context_doc = nlp(context)
            for token in context_doc:
                if token.pos_ in ['NOUN', 'PROPN'] and len(token.text) > 2:
                    keywords.add(token.text.lower())
    
    return list(keywords)[:50]  # Return top 50 keywords

def match_job_description(resume_data, job_description, job_embedding):
    """
    Match resume against job description
    
    Args:
        resume_data: Processed resume data
        job_description: Job description text
        job_embedding: Job description embedding
        
    Returns:
        dict: Matching results with scores
    """
    resume_embedding = resume_data.get('embeddings', [])
    resume_text = resume_data.get('raw_text', '').lower()
    
    # Calculate similarity with fallback
    try:
        if resume_embedding and len(resume_embedding) > 0:
            similarity_score = max(0, min(1, calculate_cosine_similarity(resume_embedding, job_embedding)))
        else:
            similarity_score = 0.5  # Default middle score if embeddings are empty
    except:
        similarity_score = 0.5
    
    # Extract keywords from job description
    job_keywords = extract_keywords(job_description)
    
    # Extract keywords from resume
    resume_keywords = extract_keywords(resume_text)
    
    # Get skills from resume
    resume_skills = resume_data.get('skills', [])
    
    # Find matches: keywords that appear in both resume and job description
    keyword_matches = 0
    matched_keywords = []
    
    for job_keyword in job_keywords:
        job_keyword_lower = job_keyword.lower()
        # Check if job keyword exists in resume text
        if job_keyword_lower in resume_text:
            keyword_matches += 1
            matched_keywords.append(job_keyword)
        else:
            # Check if any resume keyword is similar/related to job keyword
            for resume_keyword in resume_keywords:
                if job_keyword_lower in resume_keyword.lower() or resume_keyword.lower() in job_keyword_lower:
                    keyword_matches += 1
                    matched_keywords.append(job_keyword)
                    break
    
    # Also check skill matches
    skill_matches = 0
    for skill in resume_skills:
        if skill.lower() in resume_text and skill.lower() in job_description.lower():
            skill_matches += 1
    
    # Combine keyword and skill matches for total keyword score
    total_keyword_matches = min(keyword_matches + skill_matches, len(job_keywords))
    total_job_keywords = max(len(job_keywords), 1)  # Avoid division by zero
    
    print(f"[MATCHING DEBUG]")
    print(f"  Job Keywords Found: {len(job_keywords)}")
    print(f"  Resume Keywords Found: {len(resume_keywords)}")
    print(f"  Resume Skills Found: {len(resume_skills)}")
    print(f"  Keyword Matches: {keyword_matches}")
    print(f"  Skill Matches: {skill_matches}")
    print(f"  Similarity Score: {similarity_score:.4f}")
    
    return {
        'similarity_score': similarity_score,
        'matching_keywords': total_keyword_matches,
        'total_job_keywords': total_job_keywords,
        'candidate_skills': resume_skills,
        'job_keywords': job_keywords,
        'matched_keywords': matched_keywords
    }
