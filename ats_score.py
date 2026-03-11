from skill_extractor import get_all_skills

def calculate_ats_score(resume_text, extracted_skills, job_description=""):
    score = 0
    feedback = []
    
    # 1. Formatting check
    if len(resume_text) > 500:
        score += 20
        feedback.append("Good formatting and sufficient text length.")
    else:
        score += 5
        feedback.append("Resume is too short or formatting prevents text extraction.")
        
    # 2. Section detection
    text_lower = resume_text.lower()
    if 'experience' in text_lower or 'employment' in text_lower or 'work history' in text_lower:
        score += 15
        feedback.append("Experience section detected.")
    else:
        feedback.append("Missing Experience section.")
        
    if 'education' in text_lower or 'academic' in text_lower or 'degree' in text_lower or 'university' in text_lower:
        score += 15
        feedback.append("Education section detected.")
    else:
        feedback.append("Missing Education section.")

    # 3. Overall Skills presence
    all_skills = get_all_skills(extracted_skills)
    skill_count = len(all_skills)
    if skill_count > 10:
        score += 20
        feedback.append(f"Strong skill presence detected ({skill_count} skills).")
    elif skill_count > 5:
        score += 10
        feedback.append(f"Moderate skill presence detected ({skill_count} skills). Add more.")
    else:
        score += 5
        feedback.append(f"Low skill presence detected ({skill_count} skills).")
        
    # 4. Keyword Match with Job Description
    match_percentage = 0
    missing_skills = []
    if job_description:
        from skill_extractor import extract_skills
        jd_skills_dict = extract_skills(job_description)
        jd_skills = get_all_skills(jd_skills_dict)
        
        if len(jd_skills) > 0:
            matched = jd_skills.intersection(all_skills)
            missing_skills = list(jd_skills - all_skills)
            match_percentage = round((len(matched) / len(jd_skills)) * 100, 2)
            
            score += min(30, int(30 * (match_percentage / 100)))
            if match_percentage > 70:
                feedback.append(f"Excellent keyword match with job description ({match_percentage}%).")
            else:
                feedback.append(f"Moderate keyword match ({match_percentage}%). Try adding missing skills.")
        else:
            score += 30
            feedback.append("No specific recognizable technical skills found in Job Description.")
    else:
        score += 30
        feedback.append("No Job Description provided to match keywords against.")
        
    return score, feedback, match_percentage, missing_skills
