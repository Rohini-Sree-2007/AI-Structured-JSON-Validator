
import unittest
from pydantic import ValidationError
from main import AIResponse


class TestAIResponse(unittest.TestCase):

    def test_valid_data(self):
        data = {
            "name": "Rohini",
            "age": 25,
            "email": "rohini@gmail.com",
            "skills": ["Python", "AI"]
        }
        result = AIResponse(**data)
        self.assertEqual(result.name, "Rohini")

    def test_invalid_age(self):
        data = {
            "name": "Rohini",
            "age": "25",
            "email": "rohini@gmail.com",
            "skills": ["Python"]
        }
        with self.assertRaises(ValidationError):
            AIResponse(**data)

    def test_missing_field(self):
        data = {
            "name": "Rohini",
            "age": 25,
            "email": "rohini@gmail.com"
        }
        with self.assertRaises(ValidationError):
            AIResponse(**data)

    def test_extra_field(self):
        data = {
            "name": "Rohini",
            "age": 25,
            "email": "rohini@gmail.com",
            "skills": ["Python"],
            "city": "Trichy"
        }
        with self.assertRaises(ValidationError):
            AIResponse(**data)


if __name__ == "__main__":
    unittest.main()
