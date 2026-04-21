import re


def clean_text(text: str) -> str:
    """Clean and normalize text for NLP processing."""
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)
    # Remove special characters but keep essential punctuation
    text = re.sub(r'[^\w\s\-\.,;:!?]', '', text)
    # Collapse whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def extract_skills_from_text(text: str) -> list[str]:
    """Extract potential skill keywords from job description text."""
    # Common tech skill patterns
    skill_patterns = [
        r'\b(Python|Java|JavaScript|TypeScript|C\+\+|C#|Go|Rust|Ruby|PHP|Swift|Kotlin)\b',
        r'\b(React|Angular|Vue|Node\.js|Django|Flask|FastAPI|Spring|Express)\b',
        r'\b(AWS|Azure|GCP|Docker|Kubernetes|Terraform|CI/CD)\b',
        r'\b(PostgreSQL|MySQL|MongoDB|Redis|Elasticsearch|DynamoDB)\b',
        r'\b(Machine Learning|Deep Learning|NLP|Computer Vision|Data Science)\b',
        r'\b(TensorFlow|PyTorch|Scikit-learn|Pandas|NumPy)\b',
        r'\b(Git|Linux|REST|GraphQL|gRPC|WebSocket)\b',
        r'\b(HTML|CSS|SQL|NoSQL|AI|ML|DevOps|SRE)\b',
    ]
    
    skills = set()
    for pattern in skill_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        skills.update(match.strip() for match in matches)
    
    return list(skills)


# Common skill resources mapping
SKILL_RESOURCES = {
    'python': ['Python Official Tutorial', 'Automate the Boring Stuff', 'LeetCode - Python Track'],
    'javascript': ['JavaScript.info', 'Eloquent JavaScript', 'FreeCodeCamp JS Course'],
    'react': ['React Official Docs', 'Fullstack Open', 'Epic React by Kent C. Dodds'],
    'machine learning': ['Andrew Ng ML Course', 'Fast.ai', 'Kaggle Learn'],
    'sql': ['SQLBolt', 'Mode SQL Tutorial', 'LeetCode Database Problems'],
    'docker': ['Docker Official Getting Started', 'Docker for Beginners - Bret Fisher'],
    'system design': ['System Design Primer', 'Designing Data-Intensive Applications', 'ByteByteGo'],
    'data structures': ['NeetCode 150', 'Blind 75', 'Cracking the Coding Interview'],
}


def get_resources_for_skill(skill: str) -> list[str]:
    """Get learning resources for a given skill."""
    skill_lower = skill.lower()
    for key, resources in SKILL_RESOURCES.items():
        if key in skill_lower or skill_lower in key:
            return resources
    return [f"Search for '{skill}' on Coursera", f"'{skill}' tutorials on YouTube"]
