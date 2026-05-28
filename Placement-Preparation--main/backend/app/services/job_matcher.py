from typing import Any
from .resume_parser import ROLE_KEYWORDS

JOB_BANK = [
    {
        'title': 'Software Development Engineer I',
        'company': 'Nimbus Labs',
        'location': 'Bengaluru, India',
        'employment_type': 'Full-time',
        'experience': '0-2 years',
        'skills': ['python', 'java', 'data structures', 'algorithms', 'rest api'],
        'description': 'Build backend services and work on API-driven product features.',
        'role': 'SDE',
        'tags': ['Backend', 'API', 'Product']
    },
    {
        'title': 'Frontend Developer',
        'company': 'Aurora Tech',
        'location': 'Remote',
        'employment_type': 'Full-time',
        'experience': '1-3 years',
        'skills': ['react', 'javascript', 'css', 'html', 'accessibility'],
        'description': 'Develop modern interactive interfaces and internal dashboards.',
        'role': 'Frontend Developer',
        'tags': ['React', 'UI', 'Web']
    },
    {
        'title': 'DevOps Engineer',
        'company': 'CloudWave',
        'location': 'Hyderabad, India',
        'employment_type': 'Full-time',
        'experience': '2-4 years',
        'skills': ['docker', 'kubernetes', 'ci/cd', 'aws', 'terraform'],
        'description': 'Manage infrastructure workflows, deployment pipelines, and observability.',
        'role': 'DevOps Engineer',
        'tags': ['Cloud', 'Infrastructure', 'Automation']
    }
]


def recommend_jobs(role: str, resume_data: dict[str, Any], filters: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    candidates = [job for job in JOB_BANK if job['role'].lower() == role.lower()]
    if not candidates:
        candidates = JOB_BANK[:3]
    skills = set(resume_data.get('skills', []))
    for job in candidates:
        overlap = skills.intersection(set(job['skills']))
        job['match_score'] = min(100, 40 + len(overlap) * 12)
        job['reason'] = f"Matches your {len(overlap)} resume skills: {', '.join(overlap)}."
    return sorted(candidates, key=lambda j: j['match_score'], reverse=True)
