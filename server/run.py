import tkinter as tk
from app import EmotionRecognitionApp

if __name__ == "__main__":
    print("Starting Emotion Recognition System...")
    root = tk.Tk()
    app = EmotionRecognitionApp(root)
    root.mainloop()
