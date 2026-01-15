import re

def simple_match_score(resume_text: str, job_description: str) -> int:
    # Extract keywords (very basic MVP)
    def words(text: str):
        return set(re.findall(r"[a-zA-Z][a-zA-Z0-9\+\#\-]{2,}", text.lower()))

    r = words(resume_text)
    j = words(job_description)

    if not j:
        return 0

    overlap = len(r.intersection(j))
    score = int(round((overlap / len(j)) * 100))
    return max(0, min(100, score))
