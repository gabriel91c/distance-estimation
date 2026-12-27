import argparse

import cv2
import numpy as np
from camera import frames


def focal_length(distance, pixels, width):
    return distance * pixels / width


def distance_counter(focal, width, pixels):
    return focal * width / pixels


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cascade")
    parser.add_argument("--width", type=float, default=1.0, help="Object width in cm")
    args = parser.parse_args()
    if args.width <= 0:
        parser.error("Width must be positive")
    cascade = cv2.CascadeClassifier(args.cascade) if args.cascade else None
    if cascade is not None and cascade.empty():
        parser.error("Cannot load cascade")
    detector = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250))
    focal = None
    for frame in frames():
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if cascade is not None:
            boxes = cascade.detectMultiScale(gray, 1.1, 5)
            pixels = max((w for _, _, w, _ in boxes), default=0)
        else:
            markers, _, _ = detector.detectMarkers(gray)
            pixels = np.linalg.norm(markers[0][0][1] - markers[0][0][0]) if markers else 0
        key = cv2.waitKey(1) & 255
        if key == ord("q"):
            break
        if pixels and key == ord("c"):
            focal = focal_length(50, pixels, args.width)
        label = "No target" if not pixels else "C at 50 cm"
        if focal and pixels:
            label = f"{distance_counter(focal, args.width, pixels):.1f} cm"
        cv2.putText(frame, label, (10, 35), 0, 1, (0, 255, 0), 2)
        cv2.imshow("Distance", frame)


if __name__ == "__main__":
    main()
