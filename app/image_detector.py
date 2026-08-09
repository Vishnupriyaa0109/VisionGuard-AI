"""
VisionGuard AI

Image Detection Module
"""

import cv2

from app.compliance import ComplianceChecker
from app.detector import Detector


class ImageDetector:
    """Runs PPE detection on a single image."""

    def __init__(self):
        self.detector = Detector()
        self.detector.load_model()
        self.compliance = ComplianceChecker()

    def detect(self, image_path: str):

        # Run YOLO prediction
        results = self.detector.predict_image(image_path)

        # Get detected classes
        image = cv2.imread(image_path)
        detected_classes = self.detector.get_detected_classes(image)

        # Compliance
        score = self.compliance.calculate_score(detected_classes)
        missing = self.compliance.get_missing_items(detected_classes)

        # Draw detections
        annotated = results[0].plot()

        # Draw safety score
        color = (0, 255, 0) if score == 100 else (0, 0, 255)

        cv2.putText(
            annotated,
            f"Safety Score: {score}%",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            color,
            2,
        )

        # Draw detected classes
        cv2.putText(
            annotated,
            "Detected: " + ", ".join(detected_classes),
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2,
        )

        # Draw missing PPE
        cv2.putText(
            annotated,
            "Missing: " + ", ".join(missing),
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2,
        )

        cv2.imshow("VisionGuard AI - Image Detection", annotated)
        cv2.waitKey(0)
        cv2.destroyAllWindows()