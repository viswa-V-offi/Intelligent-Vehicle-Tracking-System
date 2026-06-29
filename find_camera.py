import cv2

for i in range(6):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)

    if cap.isOpened():
        ret, frame = cap.read()

        if ret:
            print(f"Camera {i} working - Frame shape: {frame.shape}")
        else:
            print(f"Camera {i} opened but no frame received")

        cap.release()
    else:
        print(f"Camera {i} not available")