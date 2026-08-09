"""
VisionGuard AI

Webcam Detection Module
"""

import cv2

from app.compliance import ComplianceChecker
from app.detector import Detector


class WebcamDetector:
    """Runs live PPE detection using webcam."""

    def __init__(self):
        self.detector = Detector()
        self.detector.load_model()
        self.compliance = ComplianceChecker()

    def start(self):

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            raise RuntimeError("Unable to open webcam.")

        while True:

            success, frame = camera.read()

            if not success:
                break

            # Run YOLO
            results = self.detector.predict(frame)

            # Get detected classes
            detected_classes = self.detector.get_detected_classes(frame)

            # Compliance
            score = self.compliance.calculate_score(detected_classes)
            missing = self.compliance.get_missing_items(detected_classes)

            # Draw detections
            annotated = results[0].plot()

            color = (0, 255, 0) if score == 100 else (0, 0, 255)

            # Safety score
            cv2.putText(
                annotated,
                f"Safety Score: {score}%",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                color,
                2,
            )

            # Detected classes
            cv2.putText(
                annotated,
                "Detected: " + ", ".join(detected_classes),
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

            # Missing PPE
            cv2.putText(
                annotated,
                "Missing: " + ", ".join(missing),
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2,
            )

            cv2.imshow(
                "VisionGuard AI - Live PPE Detection",
                annotated,
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        camera.release()
        cv2.destroyAllWindows()