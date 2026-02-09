def calculate_match(job_skills: str, resume_skills: list):
    job_set = set(job_skills.lower().split(","))
    resume_set = set(resume_skills)

    matched = job_set.intersection(resume_set)

    score = (len(matched) / len(job_set)) * 100
    return round(score, 2)
