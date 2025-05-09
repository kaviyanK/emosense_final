from deepface import DeepFace
import cv2
import logging
import base64
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmotionRecognizer:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        logger.info("Face detection model loaded")

    def analyze_frame(self, frame):
        try:
            # Convert frame to RGB (DeepFace expects RGB)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Direct emotion analysis with DeepFace
            result = DeepFace.analyze(
                img_path=rgb_frame,
                actions=['emotion'],
                enforce_detection=False,
                detector_backend='opencv'
            )
            
            if isinstance(result, list):
                result = result[0]

            # Get emotions and draw on frame
            emotions = result['emotion']
            dominant_emotion = max(emotions.items(), key=lambda x: x[1])[0]
            
            # Get face region
            face_coords = result.get('region', {})
            x = face_coords.get('x', 0)
            y = face_coords.get('y', 0)
            w = face_coords.get('w', 0)
            h = face_coords.get('h', 0)

            # Draw on frame
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, f"{dominant_emotion}", 
                       (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 
                       0.9, (0, 255, 0), 2)

            # Encode frame
            _, buffer = cv2.imencode('.jpg', frame)
            encoded_frame = base64.b64encode(buffer).decode('utf-8')

            # Prepare emotion data
            emotion_data = {
                'happy': emotions.get('happy', 0) / 100,
                'sad': emotions.get('sad', 0) / 100,
                'angry': emotions.get('angry', 0) / 100,
                'neutral': emotions.get('neutral', 0) / 100,
                'surprised': (emotions.get('surprise', 0) + emotions.get('fear', 0)) / 200
            }

            return {
                'success': True,
                'emotions': emotion_data,
                'dominant_emotion': dominant_emotion,
                'num_faces': 1,
                'annotated_frame': encoded_frame,
                'timestamp': datetime.now().timestamp()
            }

        except Exception as e:
            logger.error(f"Analysis error: {str(e)}")
            return None
