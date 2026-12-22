import json
import math
import ollama


EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2"

def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    """Calculate cosine similarity between two embedding vectors."""
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot_product / (norm1 * norm2)

def calculate_similarity_score(cv_text: str, job_description: str) -> float:
    """Compute similarity percentage (0 to 100) between CV and Job Description."""
    cv_response = ollama.embeddings(model=EMBED_MODEL, prompt=cv_text)
    job_response = ollama.embeddings(model=EMBED_MODEL, prompt=job_description)

    cv_embedding = cv_response["embedding"]
    job_embedding = job_response["embedding"]

    similarity = cosine_similarity(cv_embedding, job_embedding)
    return round(similarity * 100, 2)

def evaluate_candidate(cv_text: str, job_description: str) -> dict:
    """Use an LLM via Ollama to evaluate how well the candidate fits the job."""
    prompt = f"""
You are an expert HR Technical Recruiter. Evaluate the following candidate's CV against the Job Description.
Job Description:
{job_description}

Candidate CV:
{cv_text}

Provide ONLY a valid JSON response with these exact keys:
1. "skills": list of candidate skills
2. "experience": list of candidate work experience
3. "education": list of candidate education
4. "requirements_evaluation": list of objects for each job requirement with keys: "requirement", "status" ("Meets", "Partially Meets", or "Does Not Meet"), and "evidence" (quote from CV or "no evidence was found")
5. "recommendation": "Shortlist", "Review Later", or "Reject"
"""
    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        format="json",
    )

    return response["message"]["content"]