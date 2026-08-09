"""
VisionGuard AI
AI Detection Module

Handles:
- Loading the YOLOv8 model
- Running inference on images or frames
- Returning detection results
"""

from pathlib import Path

import cv2
from ultralytics import YOLO


MODEL_PATH = Path(__file__).parent / "models" / "best.pt"


class Detector:
    """YOLOv8 PPE Detector."""

    def __init__(self, model_path: Path = MODEL_PATH):
        self.model_path = model_path
        self.model = None

    def load_model(self) -> None:
        """
        Load the YOLO model.
        """

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"YOLO model not found:\n{self.model_path}"
            )

        self.model = YOLO(str(self.model_path))

    def predict(self, frame, confidence: float = 0.25):
        """
        Run inference on a single frame.

        Parameters
        ----------
        frame : numpy.ndarray
            OpenCV image/frame.

        confidence : float
            Minimum confidence threshold.

        Returns
        -------
        list
            YOLO detection results.
        """

        if self.model is None:
            raise RuntimeError(
                "Model is not loaded. Call load_model() first."
            )

        return self.model.predict(
            source=frame,
            conf=confidence,
            verbose=False,
        )

    def get_detected_classes(self, frame, confidence: float = 0.25):
        """
        Return unique detected class names.
        """

        results = self.predict(frame, confidence)

        detected = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                class_name = result.names[class_id]
                detected.append(class_name)

        # Remove duplicates and sort alphabetically
        return sorted(set(detected))

    def predict_image(self, image_path: str, confidence: float = 0.25):
        """
        Run inference on an image file.
        """

        image = cv2.imread(image_path)

        if image is None:
            raise FileNotFoundError(
                f"Unable to read image: {image_path}"
            )

        return self.predict(image, confidence)

    def is_loaded(self) -> bool:
        """
        Returns True if the model has been loaded.
        """

        return self.model is not None