from flask import Flask, render_template, Response
import cv2
from ultralytics import YOLO

# Create Flask app
app = Flask(__name__)

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open Webcam
camera = cv2.VideoCapture(0)

# Check camera
if not camera.isOpened():
    print("Error: Camera could not be opened")
else:
    print("Camera opened successfully")


# Home Page
@app.route('/')
def index():
    return render_template('index.html')


# Generate video frames
def generate_frames():

    while True:

        # Read frame from webcam
        success, frame = camera.read()

        if not success:
            print("Failed to capture frame")
            break

        # Run YOLO detection
        results = model(frame)

        # Draw detection boxes
        annotated_frame = results[0].plot()

        # Convert frame to jpg format
        ret, buffer = cv2.imencode('.jpg', annotated_frame)

        if not ret:
            continue

        frame = buffer.tobytes()

        # Send frame to browser
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' +
               frame +
               b'\r\n')


# Video Streaming Route
@app.route('/video_feed')
def video_feed():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


# Run Flask Application
if __name__ == '__main__':
    app.run(debug=True)