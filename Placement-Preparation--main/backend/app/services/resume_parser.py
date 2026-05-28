import re
from typing import Any

try:
    from pdfminer.high_level import extract_text as extract_pdf_text
except ImportError:  # pragma: no cover - optional dependency fallback
    extract_pdf_text = None

try:
    from docx import Document
except ImportError:  # pragma: no cover - optional dependency fallback
    Document = None

ROLE_KEYWORDS = {
    'SDE': ['data structures', 'algorithms', 'python', 'java', 'c++', 'system design', 'object oriented programming', 'git', 'sql', 'problem solving'],
    'Frontend Developer': ['javascript', 'react', 'css', 'html', 'typescript', 'responsive design', 'accessibility', 'api', 'state management'],
    'Backend Developer': ['api', 'rest', 'fastapi', 'node', 'database', 'sql', 'authentication', 'docker', 'microservices'],
    'Data Analyst': ['sql', 'excel', 'python', 'pandas', 'analytics', 'dashboard', 'visualization', 'statistics'],
    'ML Engineer': ['machine learning', 'pytorch', 'tensorflow', 'python', 'model', 'data pipeline', 'feature engineering', 'mlops'],
    'Full Stack Developer': ['react', 'node', 'api', 'database', 'docker', 'typescript', 'authentication', 'deployment'],
    'DevOps Engineer': ['docker', 'kubernetes', 'ci/cd', 'aws', 'terraform', 'monitoring', 'linux', 'automation']
}

SKILL_ALIASES = {
    'python': ['python'],
    'java': ['java'],
    'c++': ['c++', 'cpp'],
    'c': ['c'],
    'javascript': ['javascript', 'js'],
    'typescript': ['typescript'],
    'react': ['react', 'react.js', 'reactjs'],
    'next.js': ['next.js', 'nextjs'],
    'node.js': ['node.js', 'nodejs', 'node'],
    'html': ['html'],
    'css': ['css', 'tailwind'],
    'sql': ['sql', 'mysql', 'postgresql', 'postgres'],
    'mongodb': ['mongodb', 'mongo'],
    'fastapi': ['fastapi'],
    'django': ['django'],
    'flask': ['flask'],
    'aws': ['aws', 'amazon web services'],
    'docker': ['docker'],
    'kubernetes': ['kubernetes', 'k8s'],
    'git': ['git', 'github'],
    'linux': ['linux'],
    'pandas': ['pandas'],
    'numpy': ['numpy'],
    'tensorflow': ['tensorflow'],
    'pytorch': ['pytorch'],
    'machine learning': ['machine learning', 'ml'],
    'data structures': ['data structures', 'dsa'],
    'algorithms': ['algorithms', 'algorithm'],
    'system design': ['system design'],
    'object oriented programming': ['object oriented', 'oop', 'oops'],
    'rest api': ['rest api', 'restful', 'api'],
    'ci/cd': ['ci/cd', 'cicd', 'github actions']
}

ACTION_VERBS = [
    'built', 'developed', 'designed', 'implemented', 'optimized', 'deployed',
    'created', 'automated', 'integrated', 'improved', 'reduced', 'increased',
    'led', 'managed', 'analyzed'
]


def extract_resume_text(file_path: str, file_type: str) -> str:
    if file_type == 'application/pdf':
        if not extract_pdf_text:
            raise ValueError('PDF parsing dependency is missing. Install pdfminer.six.')
        return extract_pdf_text(file_path)
    if file_type in ['application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'application/msword']:
        if not Document:
            raise ValueError('DOCX parsing dependency is missing. Install python-docx.')
        doc = Document(file_path)
        return '\n'.join(paragraph.text for paragraph in doc.paragraphs)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as fd:
        return fd.read()


def extract_sections(text: str) -> dict[str, Any]:
    normalized = normalize_text(text)
    lower = f" {normalized.lower()} "

    skills = []
    for canonical, aliases in SKILL_ALIASES.items():
        if any(alias_matches(lower, alias) for alias in aliases):
            skills.append(canonical)

    education = extract_matching_lines(
        normalized,
        r'(b\.?tech|bachelor|master|m\.?tech|mba|bca|mca|university|college|institute|school|cgpa|gpa)'
    )
    projects = extract_project_lines(normalized)
    experience = extract_matching_lines(
        normalized,
        r'(\d+\+?\s*(year|month)s?|intern|internship|experience|software engineer|developer|analyst|worked)'
    )
    certifications = extract_matching_lines(
        normalized,
        r'(certification|certified|aws certified|google cloud|coursera|udemy|nptel|oracle|microsoft)'
    )
    keywords = sorted(set(skills + [kw for kw in flatten_role_keywords() if kw in lower]))
    quantified_impacts = re.findall(r'(\d+%|\d+\+|\d+x|\$\d+|\d+\s*(users|requests|records|seconds|minutes|hours))', lower)
    contact = {
        'email': bool(re.search(r'[\w\.-]+@[\w\.-]+\.\w+', normalized)),
        'phone': bool(re.search(r'(\+?\d[\d\s-]{8,}\d)', normalized)),
        'links': bool(re.search(r'(github\.com|linkedin\.com|portfolio|leetcode\.com)', lower))
    }
    sections_found = [
        name for name in ['skills', 'education', 'projects', 'experience', 'certifications']
        if re.search(name, lower)
    ]

    return {
        'skills': skills,
        'education': education[:5],
        'projects': projects[:5],
        'experience': experience[:5],
        'certifications': certifications[:5],
        'keywords': [keyword.lower() for keyword in keywords],
        'quantified_impacts': len(quantified_impacts),
        'contact': contact,
        'sections_found': sections_found,
        'word_count': len(normalized.split()),
        'action_verbs': [verb for verb in ACTION_VERBS if re.search(rf'\b{verb}\b', lower)]
    }


def build_resume_insights(parsed: dict[str, Any], role: str) -> dict[str, Any]:
    keywords = ROLE_KEYWORDS.get(role, [])
    resume_terms = set(parsed['keywords']) | set(parsed['skills'])
    matched_keywords = [kw for kw in keywords if kw.lower() in resume_terms]
    missing = [kw for kw in keywords if kw.lower() not in resume_terms]
    strengths = build_strengths(parsed, matched_keywords)
    gaps = missing[:7]
    score_breakdown = calculate_ats_score(parsed, keywords, matched_keywords)

    return {
        'strengths': strengths,
        'weaknesses': [f'Limited evidence of {gap}' for gap in gaps],
        'missing_skills': gaps,
        'learning_roadmap': build_learning_roadmap(role, gaps),
        'ats_improvement': build_ats_actions(parsed, gaps),
        'score_breakdown': score_breakdown,
        'matched_keywords': matched_keywords,
        'job_fit_score': score_breakdown['total']
    }


def normalize_text(text: str) -> str:
    return re.sub(r'\n{3,}', '\n\n', text.replace('\r', '\n')).strip()


def flatten_role_keywords() -> list[str]:
    return sorted({keyword.lower() for words in ROLE_KEYWORDS.values() for keyword in words})


def alias_matches(text: str, alias: str) -> bool:
    escaped = re.escape(alias.lower())
    return bool(re.search(rf'(?<![a-z0-9+#.]){escaped}(?![a-z0-9+#.])', text))


def extract_matching_lines(text: str, pattern: str) -> list[str]:
    matches = []
    for line in text.splitlines():
        clean = re.sub(r'\s+', ' ', line).strip(' -|')
        if clean and re.search(pattern, clean, flags=re.I):
            matches.append(clean[:220])
    return sorted(set(matches), key=matches.index)


def extract_project_lines(text: str) -> list[str]:
    project_lines = []
    capture = False
    for line in text.splitlines():
        clean = re.sub(r'\s+', ' ', line).strip(' -|')
        if not clean:
            continue
        if re.search(r'\b(projects?|academic projects?|personal projects?)\b', clean, flags=re.I):
            capture = True
            if len(clean) > 12:
                project_lines.append(clean[:260])
            continue
        if capture and re.search(r'\b(education|skills|experience|certifications|achievements)\b', clean, flags=re.I):
            capture = False
        if capture or re.search(r'\b(built|developed|created|implemented|deployed|designed)\b', clean, flags=re.I):
            project_lines.append(clean[:260])
    return sorted(set(project_lines), key=project_lines.index)


def calculate_ats_score(parsed: dict[str, Any], role_keywords: list[str], matched_keywords: list[str]) -> dict[str, int]:
    keyword_score = round((len(matched_keywords) / max(len(role_keywords), 1)) * 35)
    skills_score = min(20, len(parsed['skills']) * 3)
    project_score = min(15, len(parsed['projects']) * 5)
    impact_score = min(10, parsed.get('quantified_impacts', 0) * 3)
    experience_score = min(8, len(parsed['experience']) * 3)
    education_score = 5 if parsed['education'] else 0
    contact = parsed.get('contact', {})
    contact_score = (2 if contact.get('email') else 0) + (2 if contact.get('phone') else 0) + (3 if contact.get('links') else 0)
    action_score = min(7, len(parsed.get('action_verbs', [])))
    total = keyword_score + skills_score + project_score + impact_score + experience_score + education_score + contact_score + action_score
    total = max(20, min(100, total))
    return {
        'role_keywords': keyword_score,
        'skills': skills_score,
        'projects': project_score,
        'impact': impact_score,
        'experience': experience_score,
        'education': education_score,
        'contact': contact_score,
        'action_verbs': action_score,
        'total': total
    }


def build_strengths(parsed: dict[str, Any], matched_keywords: list[str]) -> list[str]:
    strengths = []
    if matched_keywords:
        strengths.append(f"Role keyword match: {', '.join(matched_keywords[:6])}")
    if parsed['skills']:
        strengths.append(f"Detected technical skills: {', '.join(parsed['skills'][:8])}")
    if parsed['projects']:
        strengths.append('Project experience is present, which helps ATS and recruiter screening.')
    if parsed.get('quantified_impacts', 0):
        strengths.append('Includes measurable impact, which improves resume credibility.')
    return strengths or ['Resume text was extracted successfully. Add clearer role keywords and project impact to strengthen it.']


def build_ats_actions(parsed: dict[str, Any], gaps: list[str]) -> str:
    actions = []
    if gaps:
        actions.append(f"Add exact target-role keywords where truthful: {', '.join(gaps[:5])}.")
    if not parsed.get('quantified_impacts', 0):
        actions.append('Add measurable outcomes such as performance improved by 30%, 500+ users, or reduced latency by 2s.')
    if len(parsed['projects']) < 2:
        actions.append('Include at least two strong projects with tech stack, problem, implementation, and result.')
    contact = parsed.get('contact', {})
    if not all(contact.values()):
        actions.append('Keep email, phone, GitHub/LinkedIn or portfolio links in the header.')
    actions.append('Use standard section names: Skills, Experience, Projects, Education, Certifications.')
    return ' '.join(actions)


def build_learning_roadmap(role: str, gaps: list[str]) -> str:
    if not gaps:
        return f'For {role}, move to interview practice: revise projects, system design basics, and behavioral STAR stories.'
    return (
        f'For {role}, prioritize these gaps first: {", ".join(gaps[:5])}. '
        'Build one project that visibly uses the missing skills, add it to GitHub, then describe the impact in 2-3 bullet points.'
    )
