import asyncio
import websockets
import json
import base64
import cv2
import numpy as np
from emotion_recognizer import EmotionRecognizer
import logging
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmotionAnalysisServer:
    def __init__(self):
        self.recognizer = EmotionRecognizer()
        self.processing = False

    async def handle_client_message(self, websocket, message):
        try:
            if self.processing:
                return
                
            data = json.loads(message)
            if data['type'] == 'frame':
                self.processing = True
                try:
                    # Decode image
                    img_bytes = base64.b64decode(data['data'])
                    img_array = np.frombuffer(img_bytes, dtype=np.uint8)
                    frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
                    
                    if frame is not None:
                        result = self.recognizer.analyze_frame(frame)
                        if result and result.get('success'):
                            await websocket.send(json.dumps({
                                'type': 'emotion_analysis',
                                'emotions': result['emotions'],
                                'dominant_emotion': result['dominant_emotion'],
                                'num_faces': result['num_faces'],
                                'annotated_frame': result['annotated_frame'],
                                'timestamp': result['timestamp']
                            }))
                finally:
                    self.processing = False

        except Exception as e:
            logger.error(f"Error: {str(e)}")
            self.processing = False

    async def ws_handler(self, websocket):  # Remove path parameter
        logger.info("Client connected")
        
        try:
            async for message in websocket:
                await self.handle_client_message(websocket, message)
        except websockets.exceptions.ConnectionClosed:
            logger.info("Client connection closed normally")
        except Exception as e:
            logger.error(f"WebSocket handler error: {str(e)}")
        finally:
            logger.info("Client disconnected")

async def main():
    server = EmotionAnalysisServer()
    ws_handler = server.ws_handler  # Create a reference to the handler
    async with websockets.serve(
        ws_handler,  # Use the handler reference
        "localhost",
        8000,
        ping_interval=30,
        ping_timeout=10
    ):
        logger.info("Emotion Analysis Server running on ws://localhost:8000")
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server shutting down")
