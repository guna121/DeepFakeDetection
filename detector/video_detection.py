# import cv2
# import numpy as np
# from tensorflow.keras.models import load_model

# model = load_model("model/deepfake_model.h5")

# def detect_video(video_path):

#     cap = cv2.VideoCapture(video_path)

#     fake = 0
#     total = 0

#     while True:

#         ret, frame = cap.read()

#         if not ret:
#             break

#         frame = cv2.resize(frame, (224,224))

#         frame = frame / 255.0

#         frame = np.reshape(frame,(1,224,224,3))

#         prediction = model.predict(frame)[0][0]

#         total += 1

#         if prediction > 0.5:
#             fake += 1

#     cap.release()

#     if fake > total/2:
#         return "VIDEO IS FAKE"
#     else:
#         return "VIDEO IS REAL"

import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load the model
model = load_model("model/deepfake_model.h5")

def detect_video(video_path):

    cap = cv2.VideoCapture(video_path)

    fake = 0
    total = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.resize(frame, (224,224))
        frame = frame / 255.0

        frame = np.reshape(frame, (1,224,224,3))

        prediction = model.predict(frame)[0][0]

        total += 1

        if prediction > 0.5:
            fake += 1

    cap.release()

    if total == 0:
        return "No frames detected"

    if fake > total/2:
        return "VIDEO IS FAKE"
    else:
        return "VIDEO IS REAL"