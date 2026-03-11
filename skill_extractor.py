import spacy
import re
import sys
import subprocess

# Ensure spacy model is downloaded
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

SKILL_DB = {
    "Programming Languages": ["python", "java", "c++", "c", "c#", "javascript", "typescript", "ruby", "swift", "go", "rust", "r", "php", "kotlin", "matlab", "scala", "dart"],
    "Frameworks": ["react", "angular", "vue", "django", "flask", "fastapi", "spring", "express", "node", "nodejs", "node.js", "ruby on rails", "laravel", ".net", "pytorch", "tensorflow", "keras"],
    "Tools": ["git", "docker", "kubernetes", "jenkins", "aws", "azure", "gcp", "linux", "unix", "jira", "terraform", "ansible"],
    "Databases": ["sql", "mysql", "postgresql", "mongodb", "sqlite", "oracle", "redis", "cassandra"],
    "Soft Skills": ["leadership", "communication", "teamwork", "problem solving", "time management", "adaptability", "critical thinking", "collaboration", "agile"]
}

def extract_skills(text):
    text_lower = text.lower()
    doc = nlp(text)
    
    extracted_skills = {
        "Programming Languages": [],
        "Frameworks": [],
        "Tools": [],
        "Databases": [],
        "Soft Skills": []
    }
    
    # Process text directly looking for keywords using word boundaries
    for category, skills in SKILL_DB.items():
        for skill in skills:
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                extracted_skills[category].append(skill.title() if category != "Soft Skills" else skill.capitalize())
                
    return extracted_skills

def get_all_skills(extracted_dict):
    all_s = []
    for s_list in extracted_dict.values():
        all_s.extend(s_list)
    return set(all_s)
