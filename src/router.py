import math
import re
from collections import Counter
from typing import List, Dict, Optional

class Route:
    def __init__(self, name: str, utterances: List[str]):
        self.name = name
        self.utterances = utterances

class SemanticRouter:
    def __init__(self, threshold: float = 0.2):
        self.routes: List[Route] = []
        self.threshold = threshold

    def add_route(self, route: Route):
        self.routes.append(route)

    def _tokenize(self, text: str) -> List[str]:
        text = text.lower()
        return re.findall(r'\b\w+\b', text)

    def _cosine_similarity(self, vec1: Dict[str, int], vec2: Dict[str, int]) -> float:
        intersection = set(vec1.keys()) & set(vec2.keys())
        numerator = sum([vec1[x] * vec2[x] for x in intersection])

        sum1 = sum([val**2 for val in vec1.values()])
        sum2 = sum([val**2 for val in vec2.values()])
        denominator = math.sqrt(sum1) * math.sqrt(sum2)

        if not denominator:
            return 0.0
        else:
            return float(numerator) / denominator

    def _text_to_vector(self, text: str) -> Dict[str, int]:
        tokens = self._tokenize(text)
        return dict(Counter(tokens))

    def route(self, query: str) -> Optional[str]:
        """
        Routes the query to the best matching route based on max cosine similarity
        across all utterances in that route.
        """
        if not query.strip():
            return None

        query_vec = self._text_to_vector(query)
        best_route = None
        highest_score = 0.0

        for route in self.routes:
            for utterance in route.utterances:
                utt_vec = self._text_to_vector(utterance)
                score = self._cosine_similarity(query_vec, utt_vec)
                
                if score > highest_score:
                    highest_score = score
                    best_route = route.name

        if highest_score >= self.threshold:
            return best_route
        return None

if __name__ == "__main__":
    router = SemanticRouter(threshold=0.3)
    
    billing_route = Route("billing", [
        "I want to cancel my subscription",
        "Where is my invoice?",
        "Update my credit card"
    ])
    
    tech_route = Route("technical_support", [
        "The system is crashing",
        "I am getting a 500 error",
        "How do I reset my password?"
    ])
    
    router.add_route(billing_route)
    router.add_route(tech_route)
    
    queries = [
        "Can I see my latest invoice?",
        "My app keeps crashing on startup",
        "What is the weather today?"
    ]
    
    for q in queries:
        matched = router.route(q)
        print(f"Query: '{q}' -> Route: {matched}")
