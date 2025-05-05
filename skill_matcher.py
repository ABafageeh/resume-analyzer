import json
from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SkillMatcher:
    def __init__(self, job_roles_path: str):
        with open(job_roles_path, 'r') as f:
            self.job_roles = json.load(f)

    def match(self, candidate_skills: List[str]) -> List[Tuple[str, float]]:
        """
        Returns a list of job roles with their similarity score to the candidate's skills.
        """
        results = []
        candidate_skills_str = ' '.join(candidate_skills).lower()
        for role, skills in self.job_roles.items():
            role_skills_str = ' '.join(skills).lower()
            score = self._cosine_similarity(candidate_skills_str, role_skills_str)
            results.append((role, score))
        results.sort(key=lambda x: x[1], reverse=True)
        return results

    def _cosine_similarity(self, text1: str, text2: str) -> float:
        try:
            vectorizer = CountVectorizer().fit([text1, text2])
            vectors = vectorizer.transform([text1, text2])
            sim = cosine_similarity(vectors)[0, 1]
            return sim
        except Exception as e:
            print(f"Error computing similarity: {e}")
            return 0.0 