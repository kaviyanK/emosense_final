def resize_image(image, target_size):
    from PIL import Image
    return image.resize(target_size, Image.ANTIALIAS)

def normalize_image(image):
    import numpy as np
    return (np.array(image) / 255.0).astype(np.float32)

def preprocess_image(image, target_size=(224, 224)):
    image = resize_image(image, target_size)
    image = normalize_image(image)
    return image

def convert_to_array(image):
    import numpy as np
    return np.expand_dims(np.array(image), axis=0)