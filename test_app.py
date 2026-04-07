import unittest
from fastapi.testclient import TestClient
from app import app

class TestSpamAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_home_dashboard(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])
        self.assertIn("Spam Alert Dashboard", response.text)

    def test_predict_spam(self):
        response = self.client.get("/predict?msg=free money")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["prediction"], "spam")
        self.assertIn("confidence", data)

    def test_predict_not_spam(self):
        response = self.client.get("/predict?msg=hello friend")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["prediction"], "not spam")
        self.assertIn("confidence", data)

if __name__ == "__main__":
    unittest.main()
