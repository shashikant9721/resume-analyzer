"""
NLP Processing for Resume Analysis
Uses spaCy and Sentence Transformers for embeddings and entity extraction
"""

import spacy
from sentence_transformers import SentenceTransformer

# Load models
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model...")
    import os
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# Initialize sentence transformer for embeddings
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_entities(text):
    """
    Extract named entities from resume
    
    Args:
        text: Resume text
        
    Returns:
        dict: Extracted entities (PERSON, ORG, GPE, etc.)
    """
    doc = nlp(text)
    entities = {
        'PERSON': [],
        'ORG': [],
        'GPE': [],
        'DATE': [],
        'OTHER': []
    }
    
    for ent in doc.ents:
        if ent.label_ in entities:
            entities[ent.label_].append(ent.text)
    
    return entities

def extract_skills(text):
    """
    Extract technical and soft skills from resume
    
    Args:
        text: Resume text
        
    Returns:
        list: Identified skills
    """
    # Common technical and soft skills
    skill_keywords = {
        'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin',
        'react', 'angular', 'vue', 'nodejs', 'django', 'flask', 'spring', 'fastapi',
        'sql', 'mongodb', 'postgresql', 'mysql', 'redis', 'elasticsearch',
        'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'gitlab',
        'git', 'linux', 'windows', 'macos', 'terminal', 'shell', 'bash',
        'html', 'css', 'xml', 'json', 'yaml', 'rest', 'graphql', 'api',
        'machine learning', 'deep learning', 'nlp', 'ai', 'tensorflow', 'pytorch',
        'communication', 'teamwork', 'leadership', 'problem solving', 'project management',
        'agile', 'scrum', 'kanban', 'jira', 'confluence',
        'excel', 'powerpoint', 'word', 'dataanalysis', 'tableau', 'power bi'
    }
    
    text_lower = text.lower()
    doc = nlp(text)
    
    # Extract skills by matching keywords
    found_skills = []
    for skill in skill_keywords:
        if skill in text_lower:
            found_skills.append(skill.title())
    
    # Also extract noun phrases as potential skills
    for noun_chunk in doc.noun_chunks:
        chunk_text = noun_chunk.text.lower()
        if len(chunk_text.split()) <= 3:  # Multi-word skills up to 3 words
            if any(char.isalpha() for char in chunk_text):
                found_skills.append(noun_chunk.text)
    
    return list(set(found_skills))  # Remove duplicates

def get_embeddings(text):
    """
    Generate embeddings for resume text
    
    Args:
        text: Resume text
        
    Returns:
        list: Embedding vector
    """
    embeddings = embedding_model.encode(text)
    return embeddings.tolist()

def process_resume(resume_text):
    """
    Process resume text and extract features
    
    Args:
        resume_text: Full resume text
        
    Returns:
        dict: Processed resume data
    """
    entities = extract_entities(resume_text)
    skills = extract_skills(resume_text)
    embeddings = get_embeddings(resume_text)
    
    return {
        'entities': entities,
        'skills': skills,
        'embeddings': embeddings,
        'raw_text': resume_text
    }
