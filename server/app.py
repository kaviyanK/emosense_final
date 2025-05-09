import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
from PIL import Image, ImageTk
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from emotion_recognizer import EmotionRecognizer

class EmotionRecognitionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Emotion Recognition App")
        self.root.geometry("1000x600")
        
        self.recognizer = EmotionRecognizer()
        
        # Create UI elements
        self.create_widgets()
        
        # Initialize variables
        self.image_path = None
        self.webcam_active = False
        self.cap = None
        
    def create_widgets(self):
        # Create frames
        self.left_frame = tk.Frame(self.root, width=500, height=600)
        self.left_frame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        self.right_frame = tk.Frame(self.root, width=500, height=600)
        self.right_frame.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Image display area
        self.image_label = tk.Label(self.left_frame, text="No image selected")
        self.image_label.pack(fill=tk.BOTH, expand=True)
        
        # Buttons
        self.button_frame = tk.Frame(self.left_frame)
        self.button_frame.pack(fill=tk.X, pady=10)
        
        self.select_button = tk.Button(self.button_frame, text="Select Image", command=self.select_image)
        self.select_button.pack(side=tk.LEFT, padx=5)
        
        self.webcam_button = tk.Button(self.button_frame, text="Start Webcam", command=self.toggle_webcam)
        self.webcam_button.pack(side=tk.LEFT, padx=5)
        
        self.analyze_button = tk.Button(self.button_frame, text="Analyze Image", command=self.analyze_image)
        self.analyze_button.pack(side=tk.LEFT, padx=5)
        
        # Results area
        self.result_label = tk.Label(self.right_frame, text="Emotion Analysis Results")
        self.result_label.pack(pady=10)
        
        # Frame for the plot
        self.plot_frame = tk.Frame(self.right_frame)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)
    
    def select_image(self):
        # If webcam is active, stop it first
        if self.webcam_active:
            self.toggle_webcam()
            
        self.image_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png")]
        )
        
        if self.image_path:
            self.display_image(self.image_path)
    
    def toggle_webcam(self):
        if self.webcam_active:
            # Stop webcam
            self.webcam_active = False
            self.cap.release()
            self.webcam_button.config(text="Start Webcam")
            self.image_label.config(text="No image selected")
        else:
            # Start webcam
            self.cap = cv2.VideoCapture(0)
            if self.cap.isOpened():
                self.webcam_active = True
                self.webcam_button.config(text="Stop Webcam")
                self.update_webcam_feed()
            else:
                messagebox.showerror("Error", "Could not open webcam")
    
    def update_webcam_feed(self):
        if self.webcam_active:
            ret, frame = self.cap.read()
            if ret:
                # Process frame for display
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Try to detect emotions
                try:
                    result = self.recognizer.detect_emotion_from_image(frame_rgb)
                    if result:
                        frame_rgb = result['image']
                        self.update_results_chart(result['emotions'], result['num_faces'])
                except Exception as e:
                    print(f"Webcam feed error: {str(e)}")
                
                img = Image.fromarray(frame_rgb)
                img = self.resize_image(img, 480)
                img_tk = ImageTk.PhotoImage(image=img)
                
                self.image_label.config(image=img_tk)
                self.image_label.image = img_tk
                
                if self.webcam_active:
                    self.root.after(30, self.update_webcam_feed)
            else:
                self.toggle_webcam()  # Stop webcam if frame can't be read
    
    def display_image(self, path):
        try:
            img = Image.open(path)
            img = self.resize_image(img, 480)
            img_tk = ImageTk.PhotoImage(image=img)
            
            self.image_label.config(image=img_tk)
            self.image_label.image = img_tk
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open image: {str(e)}")
    
    def resize_image(self, img, max_height):
        width, height = img.size
        if height > max_height:
            ratio = max_height / height
            width = int(width * ratio)
            height = max_height
            img = img.resize((width, height), Image.LANCZOS)
        return img
    
    def analyze_image(self):
        if not self.image_path or self.webcam_active:
            messagebox.showinfo("Info", "Please select an image first")
            return
        
        try:
            result = self.recognizer.detect_emotion_from_image(self.image_path)
            
            if result:
                # Update image with detection
                img = Image.fromarray(result['image'])
                img = self.resize_image(img, 480)
                img_tk = ImageTk.PhotoImage(image=img)
                
                self.image_label.config(image=img_tk)
                self.image_label.image = img_tk
                
                # Update results chart with number of faces
                self.update_results_chart(result['emotions'], result['num_faces'])
            else:
                messagebox.showwarning("Warning", "No emotions detected in the image")
                
        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed: {str(e)}")
    
    def update_results_chart(self, emotion_data, num_faces=1):
        # Clear previous plot
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        
        # Create new plot
        fig, ax = plt.subplots(figsize=(5, 4))
        emotions = list(emotion_data.keys())
        values = list(emotion_data.values())
        
        ax.bar(emotions, values, color='skyblue')
        ax.set_xlabel('Emotions')
        ax.set_ylabel('Confidence (%)')
        ax.set_title(f'Average Emotion Analysis Results\n(Detected Faces: {num_faces})')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Embed the plot in tkinter
        canvas = FigureCanvasTkAgg(fig, self.plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = EmotionRecognitionApp(root)
    root.mainloop()
