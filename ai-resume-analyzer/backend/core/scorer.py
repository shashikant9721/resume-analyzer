"""
ATS Resume Scorer
Calculates weighted ATS (Applicant Tracking System) score
"""

def score_resume(matching_results, resume_data):
    """
    Calculate weighted ATS score for resume
    
    Args:
        matching_results: Results from job matching
        resume_data: Processed resume data
        
    Returns:
        dict: Scoring breakdown and final score
    """
    
    # Weight components
    similarity_weight = 0.40
    keyword_weight = 0.35
    skill_weight = 0.25
    
    # Extract scores and ensure they are valid
    similarity_score = max(0, min(1, matching_results.get('similarity_score', 0.5)))
    
    # Calculate keyword match percentage
    matching_keywords = matching_results.get('matching_keywords', 0)
    total_keywords = max(matching_results.get('total_job_keywords', 1), 1)
    
    # Calculate keyword score - with better baseline and calculation
    if total_keywords > 0:
        # Base score from keyword matches
        keyword_match_ratio = min(matching_keywords / total_keywords, 1.0)
        
        # If we have matches, use them; otherwise give higher baseline
        if matching_keywords > 0:
            keyword_score = keyword_match_ratio
        else:
            # Higher baseline when job keywords are extracted but no matches yet
            keyword_score = 0.35
    else:
        keyword_score = 0.3
    
    # Calculate skill score based on identified skills
    skills = resume_data.get('skills', [])
    
    if skills:
        # Base skill score from number of skills (normalized to 8 as max for better scoring)
        skill_score = min(len(skills) / 8, 1.0)
        
        # Apply boost if resume has good skill coverage
        if len(skills) >= 8:
            skill_score = min(skill_score * 1.2, 1.0)
        elif len(skills) >= 5:
            skill_score = min(skill_score * 1.15, 1.0)
        elif len(skills) >= 3:
            skill_score = min(skill_score * 1.1, 1.0)
    else:
        # Higher baseline when no skills found
        skill_score = 0.4
    
    # Calculate final ATS score (0-100)
    ats_score = (
        (similarity_score * similarity_weight) +
        (keyword_score * keyword_weight) +
        (skill_score * skill_weight)
    ) * 100
    
    # Ensure score is between 0 and 100
    ats_score = max(0, min(100, ats_score))
    
    # Debug logging
    print(f"[SCORING DEBUG]")
    print(f"  Similarity: {similarity_score:.2f} -> {similarity_score * 100:.2f}%")
    print(f"  Keyword: {keyword_score:.2f} -> {keyword_score * 100:.2f}%")
    print(f"  Skill: {skill_score:.2f} -> {skill_score * 100:.2f}%")
    print(f"  ATS Score: {ats_score:.2f}%")
    
    return {
        'ats_score': round(ats_score, 2),
        'similarity_component': round(similarity_score * 100, 2),
        'keyword_component': round(keyword_score * 100, 2),
        'skill_component': round(skill_score * 100, 2),
        'breakdown': {
            'similarity_weight': similarity_weight,
            'keyword_weight': keyword_weight,
            'skill_weight': skill_weight
        }
    }

def get_score_feedback(ats_score):
    """
    Generate feedback based on ATS score
    
    Args:
        ats_score: ATS score (0-100)
        
    Returns:
        dict: Feedback and recommendations
    """
    if ats_score >= 80:
        feedback = "Excellent match for this position"
        recommendation = "Highly recommended to proceed"
    elif ats_score >= 60:
        feedback = "Good match for this position"
        recommendation = "Recommended for further review"
    elif ats_score >= 40:
        feedback = "Moderate match for this position"
        recommendation = "Consider for interview if needed"
    else:
        feedback = "Limited match for this position"
        recommendation = "Review qualifications carefully"
    
    return {
        'feedback': feedback,
        'recommendation': recommendation,
        'score_range': f"{ats_score:.0f}/100"
    }
