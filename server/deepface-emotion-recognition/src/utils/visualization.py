def display_emotion(image, predicted_emotion, confidence_score):
    import matplotlib.pyplot as plt

    plt.imshow(image)
    plt.title(f'Predicted Emotion: {predicted_emotion} (Confidence: {confidence_score:.2f})')
    plt.axis('off')
    plt.show()

def plot_emotion_distribution(emotion_counts):
    import matplotlib.pyplot as plt

    emotions = list(emotion_counts.keys())
    counts = list(emotion_counts.values())

    plt.bar(emotions, counts, color='skyblue')
    plt.xlabel('Emotions')
    plt.ylabel('Counts')
    plt.title('Emotion Distribution')
    plt.xticks(rotation=45)
    plt.show()