from flask import Flask, render_template, request
import os

from detector.image_detection import detect_image
from detector.video_detection import detect_video

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():

    file = request.files["file"]

    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(path)

    if file.filename.endswith((".jpg", ".jpeg", ".png")):

        result = detect_image(path)

    elif file.filename.endswith((".mp4", ".avi", ".mov")):

        result = detect_video(path)

    else:

        result = "Unsupported file format"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)