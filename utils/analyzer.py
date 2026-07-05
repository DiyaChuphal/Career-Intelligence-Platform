import re

# ---- Skill keywords to search for ----
SKILL_KEYWORDS = [
    "python", "java", "c++", "c", "sql", "javascript", "typescript", "html", "css",
    "machine learning", "deep learning", "data analysis", "data science", "nlp",
    "pandas", "numpy", "matplotlib", "scikit-learn", "tensorflow", "pytorch", "keras", "seaborn",
    "power bi", "excel", "tableau", "streamlit", "flask", "django", "fastapi",
    "git", "github", "docker", "kubernetes", "aws", "azure", "gcp", "linux",
    "react", "angular", "vue", "node.js", "next.js", "rest api", "graphql",
    "figma", "canva", "adobe xd", "wireframing", "user research", "prototyping",
    "seo", "google analytics", "content writing", "social media marketing",
    "financial modeling", "accounting", "excel modeling", "valuation",
    "recruitment", "payroll", "employee relations",
    "communication", "leadership", "teamwork", "problem solving",
    "project management", "agile", "scrum", "jira",
    "solidworks", "autocad", "mysql", "mongodb", "postgresql",
    "r", "kotlin", "swift", "android", "ios", "flutter", "react native",
    "cybersecurity", "network security", "penetration testing", "ethical hacking"
]

# ---- Career streams: each maps to a set of representative roles ----
CAREER_STREAMS = {
    "Software Engineering": ["Software Engineer", "SDE I", "Backend Engineer", "Full Stack Engineer"],
    "Frontend Development": ["Frontend Engineer", "UI Engineer", "React Developer"],
    "Data Science & Analytics": ["Data Analyst", "Data Scientist", "Business Analyst", "BI Developer"],
    "AI / Machine Learning": ["Machine Learning Engineer", "AI Engineer", "Research Scientist"],
    "DevOps & Cloud": ["DevOps Engineer", "Cloud Engineer", "Site Reliability Engineer"],
    "Cybersecurity": ["Security Analyst", "Penetration Tester", "SOC Analyst"],
    "UI/UX Design": ["UI/UX Designer", "Product Designer", "Interaction Designer"],
    "Digital Marketing": ["Digital Marketing Executive", "SEO Specialist", "Content Marketer"],
    "Finance & Accounting": ["Financial Analyst", "Accountant", "Investment Analyst"],
    "Human Resources": ["HR Executive", "Talent Acquisition Specialist", "HR Business Partner"],
}

# ---- Job roles and the skills each one commonly needs ----
ROLE_SKILL_MAP = {
    "Software Engineer": ["python", "java", "c++", "git", "github", "problem solving"],
    "Frontend Engineer": ["html", "css", "javascript", "react", "typescript", "figma"],
    "Data Analyst": ["python", "sql", "excel", "power bi", "tableau", "pandas", "data analysis"],
    "Data Scientist": ["python", "machine learning", "pandas", "numpy", "scikit-learn", "data science"],
    "Machine Learning Engineer": ["python", "machine learning", "deep learning", "tensorflow", "pytorch"],
    "DevOps Engineer": ["docker", "kubernetes", "aws", "linux", "git", "azure"],
    "Security Analyst": ["cybersecurity", "network security", "penetration testing", "linux", "ethical hacking"],
    "UI/UX Designer": ["figma", "adobe xd", "wireframing", "user research", "prototyping"],
    "Digital Marketing Executive": ["seo", "google analytics", "content writing", "social media marketing"],
    "Financial Analyst": ["excel", "financial modeling", "valuation", "communication"],
    "HR Executive": ["recruitment", "payroll", "employee relations", "communication"],
}

# ---- Curated, general (non-fabricated) resource pointers for common skill gaps ----
SKILL_RESOURCES = {
    "python": "freeCodeCamp's Python course or the official Python docs tutorial",
    "sql": "Mode's SQL tutorial or W3Schools SQL",
    "excel": "Microsoft's official Excel training site",
    "power bi": "Microsoft Learn's Power BI path",
    "tableau": "Tableau's free public training videos",
    "machine learning": "Andrew Ng's Machine Learning course on Coursera",
    "deep learning": "the Deep Learning Specialization on Coursera",
    "tensorflow": "TensorFlow's official 'Learn' documentation",
    "pytorch": "PyTorch's official 60-minute beginner tutorial",
    "docker": "Docker's official 'Get Started' guide",
    "kubernetes": "Kubernetes' official basics tutorial",
    "aws": "AWS Skill Builder's free tier courses",
    "figma": "Figma's official YouTube tutorials",
    "seo": "Google's own SEO Starter Guide",
    "financial modeling": "Corporate Finance Institute's free modeling resources",
    "git": "the official Git-SCM 'Pro Git' free book",
    "react": "the official React.dev learn section",
}


def _normalize(text):
    """Lowercase and normalize separators so 'problem-solving' matches 'problem solving'."""
    text = text.lower()
    text = re.sub(r'[-_/]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text


def extract_skills(text):
    """Find which known skills appear in the resume text, using word-boundary
    matching so short skills like 'c' or 'r' don't false-positive inside
    unrelated words like 'science' or 'career'."""
    text_norm = _normalize(text)
    found_skills = []
    for skill in SKILL_KEYWORDS:
        skill_norm = _normalize(skill)
        pattern = r'(?<![a-z0-9])' + re.escape(skill_norm) + r'(?![a-z0-9])'
        if re.search(pattern, text_norm):
            found_skills.append(skill)
    return found_skills


def match_roles(found_skills):
    """Score each role based on how many of its required skills were found."""
    found_set = set(found_skills)
    results = []
    for role, required_skills in ROLE_SKILL_MAP.items():
        required_set = set(required_skills)
        matched = found_set & required_set
        match_percent = round((len(matched) / len(required_set)) * 100) if required_set else 0
        results.append({
            "role": role,
            "match_percent": match_percent,
            "matched_skills": sorted(matched),
            "missing_skills": sorted(required_set - found_set)
        })
    results.sort(key=lambda r: r["match_percent"], reverse=True)
    return results


def get_resource_suggestions(missing_skills, limit=5):
    """Return learning resource suggestions for the top missing skills that have one."""
    suggestions = []
    for skill in missing_skills:
        if skill in SKILL_RESOURCES:
            suggestions.append((skill, SKILL_RESOURCES[skill]))
        if len(suggestions) >= limit:
            break
    return suggestions


def completeness_score(text, email, phone, found_skills):
    """Score the resume out of 100 based on presence of key elements."""
    score = 0
    breakdown = {}

    if email:
        score += 20
        breakdown["Contact email"] = True
    else:
        breakdown["Contact email"] = False

    if phone:
        score += 15
        breakdown["Phone number"] = True
    else:
        breakdown["Phone number"] = False

    if len(found_skills) >= 5:
        score += 25
        breakdown["Sufficient skills listed (5+)"] = True
    else:
        breakdown["Sufficient skills listed (5+)"] = False

    text_norm = _normalize(text)

    if "experience" in text_norm or "internship" in text_norm or "project" in text_norm:
        score += 20
        breakdown["Experience/projects section"] = True
    else:
        breakdown["Experience/projects section"] = False

    if "education" in text_norm or "b.tech" in text_norm or "university" in text_norm or "college" in text_norm:
        score += 10
        breakdown["Education section"] = True
    else:
        breakdown["Education section"] = False

    if len(text.split()) >= 150:
        score += 10
        breakdown["Adequate length"] = True
    else:
        breakdown["Adequate length"] = False

    return score, breakdown