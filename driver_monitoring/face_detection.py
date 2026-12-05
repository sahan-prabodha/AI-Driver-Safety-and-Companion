
import cv2
import mediapipe as mp
from pathlib import Path


class FaceDetector:

    # Object initializing
    def __init__(self):

        model_path = (
                Path(__file__).parent.parent
                / "models"
                / "blaze_face_short_range.tflite"
        )

        if not model_path.exists():
            raise FileNotFoundError(
                f"Face detection model not found: {model_path}"
            )

        base_options = mp.tasks.BaseOptions(
            model_asset_path=str(model_path)
        )

        options = mp.tasks.vision.FaceDetectorOptions(
            base_options=base_options,
            running_mode=mp.tasks.vision.RunningMode.IMAGE,
            min_detection_confidence=0.5
        )

        self.face_detector = (
            mp.tasks.vision.FaceDetector.create_from_options(options)
        )

    # Face Detection
    def detect_faces(self, frame):

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        results = self.face_detector.detect(mp_image)

        faces = []

        if not results.detections:
            return faces

        for detection in results.detections:

            bounding_box = detection.bounding_box

            x = bounding_box.origin_x
            y = bounding_box.origin_y
            w = bounding_box.width
            h = bounding_box.height

            faces.append((x, y, w, h))

        return faces

    # Release Face Detector
    def release(self):

        self.face_detector.close()
        print("Face detector released.")
