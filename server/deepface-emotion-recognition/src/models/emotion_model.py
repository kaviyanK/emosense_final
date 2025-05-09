class EmotionModel:
    def __init__(self):
        from deepface import DeepFace
        self.model = None

    def load_model(self):
        self.model = DeepFace.build_model("Emotion")

    def predict_emotion(self, img_path):
        if self.model is None:
            raise Exception("Model is not loaded. Please call load_model() first.")
        analysis = DeepFace.analyze(img_path, actions=['emotion'], models={'emotion': self.model})
        return analysis

    def process_results(self, analysis):
        emotions = {}
        for result in analysis:
            emotions[result['dominant_emotion']] = result['emotion'][result['dominant_emotion']]
        return emotions