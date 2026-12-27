import cv2


def frames():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Camera 0 unavailable")
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                break
            yield frame
    finally:
        camera.release()
        cv2.destroyAllWindows()
