"""
VisionGuard AI

Application Entry Point
"""

from app.image_detector import ImageDetector
from app.webcam_detector import WebcamDetector


def main():
    """VisionGuard AI Main Menu."""

    while True:

        print("\n" + "=" * 40)
        print("       VisionGuard AI")
        print("=" * 40)
        print("1. Detect PPE from Image")
        print("2. Detect PPE from Webcam")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            image_path = input("\nEnter image path: ").strip()

            detector = ImageDetector()
            detector.detect(image_path)

        elif choice == "2":

            detector = WebcamDetector()
            detector.start()

        elif choice == "3":

            print("\nThank you for using VisionGuard AI.")
            break

        else:

            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
