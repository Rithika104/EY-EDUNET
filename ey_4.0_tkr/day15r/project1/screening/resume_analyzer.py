"""
AI-Powered Resume Analyzer
Extracts skills from resumes and matches them against company requirements
"""
import os
import re
import json
from pathlib import Path
from .models import CompanyRequirement

# Common technical skills database
COMMON_SKILLS = {
    'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin', 'go', 'rust', 'typescript', 'r', 'matlab', 'scala'],
    'web': ['html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 'flask', 'spring', 'asp.net', 'jquery', 'bootstrap', 'tailwind'],
    'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'redis', 'cassandra', 'dynamodb', 'sqlite', 'mariadb'],
    'cloud': ['aws', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes', 'jenkins', 'terraform', 'ansible'],
    'data_science': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy', 'data analysis', 'nlp', 'computer vision'],
    'mobile': ['android', 'ios', 'react native', 'flutter', 'xamarin', 'swift', 'kotlin'],
    'tools': ['git', 'github', 'gitlab', 'jira', 'confluence', 'slack', 'visual studio', 'vs code', 'intellij'],
    'soft_skills': ['communication', 'teamwork', 'leadership', 'problem solving', 'critical thinking', 'time management', 'adaptability', 'creativity']
}

def extract_text_from_file(file_path):
    """Extract text from resume file (supports .txt, .pdf, .docx)"""
    file_extension = Path(file_path).suffix.lower()
    
    try:
        if file_extension == '.txt':
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        
        elif file_extension == '.pdf':
            try:
                import PyPDF2
                text = ""
                with open(file_path, 'rb') as f:
                    pdf_reader = PyPDF2.PdfReader(f)
                    for page in pdf_reader.pages:
                        text += page.extract_text()
                return text
            except ImportError:
                # Fallback: simple text extraction
                with open(file_path, 'rb') as f:
                    return f.read().decode('utf-8', errors='ignore')
        
        elif file_extension in ['.doc', '.docx']:
            try:
                import docx
                doc = docx.Document(file_path)
                return '\n'.join([paragraph.text for paragraph in doc.paragraphs])
            except ImportError:
                # Fallback
                with open(file_path, 'rb') as f:
                    return f.read().decode('utf-8', errors='ignore')
        
        else:
            # Try to read as text
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
    
    except Exception as e:
        print(f"Error extracting text: {e}")
        return ""


def extract_skills(text):
    """Extract skills from resume text using pattern matching"""
    text_lower = text.lower()
    found_skills = []
    
    # Search for all known skills
    for category, skills in COMMON_SKILLS.items():
        for skill in skills:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.append({
                    'name': skill.title(),
                    'category': category.replace('_', ' ').title()
                })
    
    # Remove duplicates
    unique_skills = []
    seen = set()
    for skill in found_skills:
        if skill['name'].lower() not in seen:
            unique_skills.append(skill)
            seen.add(skill['name'].lower())
    
    return unique_skills


def get_company_requirements():
    """Get company's required skills from database"""
    requirements = CompanyRequirement.objects.all()
    
    # If no requirements exist, create default ones
    if not requirements.exists():
        default_skills = [
            ('Python', 'Programming', 5),
            ('JavaScript', 'Programming', 4),
            ('React', 'Web Development', 4),
            ('Django', 'Web Development', 4),
            ('SQL', 'Database', 4),
            ('Git', 'Tools', 3),
            ('Communication', 'Soft Skills', 5),
            ('Problem Solving', 'Soft Skills', 5),
            ('Teamwork', 'Soft Skills', 4),
            ('Machine Learning', 'Data Science', 3),
        ]
        
        for skill_name, category, priority in default_skills:
            CompanyRequirement.objects.create(
                skill_name=skill_name,
                category=category,
                priority=priority
            )
        
        requirements = CompanyRequirement.objects.all()
    
    return list(requirements.values('skill_name', 'category', 'priority'))


def calculate_match_score(found_skills, required_skills):
    """Calculate how well the resume matches company requirements"""
    if not required_skills:
        return 75.0  # Default score if no requirements
    
    found_skill_names = {skill['name'].lower() for skill in found_skills}
    
    total_weight = sum(skill['priority'] for skill in required_skills)
    matched_weight = 0
    
    for req_skill in required_skills:
        if req_skill['skill_name'].lower() in found_skill_names:
            matched_weight += req_skill['priority']
    
    # Calculate percentage
    score = (matched_weight / total_weight) * 100 if total_weight > 0 else 0
    
    # Ensure score is between 0 and 100
    return min(100.0, max(0.0, score))


def identify_missing_skills(found_skills, required_skills):
    """Identify skills that are required but not found in resume"""
    found_skill_names = {skill['name'].lower() for skill in found_skills}
    
    missing = []
    for req_skill in required_skills:
        if req_skill['skill_name'].lower() not in found_skill_names:
            missing.append({
                'name': req_skill['skill_name'],
                'category': req_skill['category'],
                'priority': req_skill['priority']
            })
    
    # Sort by priority (highest first)
    missing.sort(key=lambda x: x['priority'], reverse=True)
    
    return missing


def generate_recommendations(missing_skills):
    """Generate learning recommendations for missing skills"""
    recommendations = []
    
    learning_resources = {
        'python': 'Learn Python through interactive tutorials on Codecademy or Python.org',
        'javascript': 'Master JavaScript with freeCodeCamp or JavaScript.info',
        'react': 'Build React apps with the official React tutorial and documentation',
        'django': 'Learn Django web framework through Django Girls tutorial',
        'sql': 'Practice SQL queries on SQLZoo or Khan Academy',
        'machine learning': 'Start with Andrew Ng\'s Machine Learning course on Coursera',
        'git': 'Learn version control with Git through GitHub Learning Lab',
        'communication': 'Improve communication skills through Toastmasters or online courses',
        'problem solving': 'Practice problem-solving on LeetCode, HackerRank, or CodeWars',
        'teamwork': 'Develop teamwork skills through collaborative projects and group activities',
    }
    
    for skill in missing_skills[:10]:  # Top 10 missing skills
        skill_name_lower = skill['name'].lower()
        
        # Find matching resource
        resource = None
        for key, value in learning_resources.items():
            if key in skill_name_lower or skill_name_lower in key:
                resource = value
                break
        
        if not resource:
            resource = f"Search for '{skill['name']}' courses on Udemy, Coursera, or YouTube"
        
        recommendations.append({
            'skill': skill['name'],
            'category': skill['category'],
            'priority': skill['priority'],
            'resource': resource
        })
    
    return recommendations


def analyze_resume(file_path):
    """
    Main function to analyze a resume
    Returns: dict with score, found_skills, missing_skills, and recommendations
    """
    # Extract text from resume
    resume_text = extract_text_from_file(file_path)
    
    if not resume_text:
        return {
            'score': 0,
            'found_skills': [],
            'missing_skills': [],
            'recommendations': []
        }
    
    # Extract skills from resume
    found_skills = extract_skills(resume_text)
    
    # Get company requirements
    required_skills = get_company_requirements()
    
    # Calculate match score
    score = calculate_match_score(found_skills, required_skills)
    
    # Identify missing skills
    missing_skills = identify_missing_skills(found_skills, required_skills)
    
    # Generate recommendations
    recommendations = generate_recommendations(missing_skills)
    
    return {
        'score': round(score, 2),
        'found_skills': found_skills,
        'missing_skills': missing_skills,
        'recommendations': recommendations
    }
