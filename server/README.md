# Emotion Recognition System

This application uses the DeepFace library to detect emotions in images and via webcam feed.

## Features

- Detect emotions from images (angry, disgust, fear, happy, sad, surprise, neutral)
- Real-time emotion detection from webcam feed
- Visualization of emotion confidence scores
- Simple GUI interface

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Run the application:

```bash
python app.py
```

For command-line usage without GUI:

```bash
python emotion_recognizer.py
```

## Usage

### GUI Application

1. Click "Select Image" to choose an image for analysis
2. Click "Analyze Image" to detect emotions in the selected image
3. Click "Start Webcam" for real-time emotion detection (click again to stop)

### Command Line Usage

Open `emotion_recognizer.py` and modify the example usage section at the bottom of the file:

```python
# For image analysis
result = recognizer.detect_emotion_from_image("path/to/your/image.jpg")
if result:
    plt.imshow(result['image'])
    plt.title(f"Detected Emotion: {result['dominant_emotion']}")
    plt.axis('off')
    plt.show()
    recognizer.plot_emotion_results(result['emotions'])

# For real-time webcam analysis
recognizer.detect_emotion_realtime()
```

## Requirements

- Python 3.7+
- DeepFace 0.0.79+
- OpenCV
- NumPy
- Matplotlib
- Pillow

## Troubleshooting

If you encounter NumPy compatibility issues, follow these steps:

1. Uninstall existing packages:
```bash
pip uninstall numpy opencv-python deepface matplotlib pillow
```

2. Install packages in the correct order:
```bash
pip install -r requirements.txt
```

Note: This application requires specific package versions to ensure compatibility:
- NumPy 1.24.3
- OpenCV 4.8.1.78
- Other dependencies as specified in requirements.txt
