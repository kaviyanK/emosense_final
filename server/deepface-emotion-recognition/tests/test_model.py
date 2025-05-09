import unittest
from src.models.emotion_model import EmotionModel

class TestEmotionModel(unittest.TestCase):

    def setUp(self):
        self.model = EmotionModel()

    def test_load_model(self):
        self.assertTrue(self.model.load_model())

    def test_predict_emotion(self):
        test_image_path = "path/to/test/image.jpg"  # Replace with a valid image path
        prediction = self.model.predict_emotion(test_image_path)
        self.assertIn('emotion', prediction)
        self.assertIn('confidence', prediction)

if __name__ == '__main__':
    unittest.main()