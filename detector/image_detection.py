import cv2
import numpy as np

def detect_image(image_path):
    
    image = cv2.imread(image_path)

    if image is None:
        return "Image not found"

    # Resize for model
    image = cv2.resize(image, (224,224))
    image = image / 255.0

    # Dummy prediction example
    prediction = np.random.rand()

    if prediction > 0.5:
        return "Fake Image"
    else:
        return "Real Image"
        