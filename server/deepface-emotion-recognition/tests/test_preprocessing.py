import unittest
from src.utils.preprocessing import preprocess_image

class TestPreprocessing(unittest.TestCase):

    def test_preprocess_image(self):
        # Test case for a sample image
        image_path = 'path/to/sample/image.jpg'
        processed_image = preprocess_image(image_path)
        
        # Check if the processed image is not None
        self.assertIsNotNone(processed_image)
        
        # Check if the processed image has the expected shape
        self.assertEqual(processed_image.shape, (224, 224, 3))  # Assuming the model expects 224x224 images

    def test_invalid_image_path(self):
        # Test case for an invalid image path
        with self.assertRaises(FileNotFoundError):
            preprocess_image('invalid/path/to/image.jpg')

if __name__ == '__main__':
    unittest.main()