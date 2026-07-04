import unittest
from src.router import SemanticRouter, Route

class TestSemanticRouter(unittest.TestCase):
    def setUp(self):
        self.router = SemanticRouter(threshold=0.25)
        self.router.add_route(Route("sales", ["buy product", "pricing plan"]))
        self.router.add_route(Route("support", ["fix bug", "need help with error"]))

    def test_routing_success(self):
        # "buy a product" should match "buy product"
        res = self.router.route("I want to buy a product")
        self.assertEqual(res, "sales")
        
        # "help with error" should match "need help with error"
        res = self.router.route("help with error please")
        self.assertEqual(res, "support")

    def test_routing_fallback_due_to_threshold(self):
        # No overlap at all
        res = self.router.route("what is the capital of France")
        self.assertIsNone(res)

    def test_empty_query(self):
        self.assertIsNone(self.router.route(""))
        self.assertIsNone(self.router.route("   "))

    def test_cosine_similarity_exact(self):
        vec1 = self.router._text_to_vector("hello world")
        vec2 = self.router._text_to_vector("hello world")
        score = self.router._cosine_similarity(vec1, vec2)
        self.assertAlmostEqual(score, 1.0)

if __name__ == "__main__":
    unittest.main()
