import cv2
import mediapipe as mp
from pathlib import Path


class FacialLandmarkDetector:

    def __init__(self):
        model_path = (Path(__file__).parent.parent/ "models" / "face_landmarker.task")
        if not model_path.exists():
            raise FileNotFoundError(f"Face Landmarker model not found: {model_path}")

        base_options = mp.tasks.BaseOptions(model_asset_path = str(model_path))

        options = mp.tasks.vision.FaceLandmarkerOptions(base_options=base_options,running_mode=mp.tasks.vision.RunningMode.VIDEO,num_faces=1)

        self.facelandmarker = ( mp.tasks.vision.FaceLandmarker.create_from_options(options))


    def detect_landmarks(self, frame, timestamp_ms):

        rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        results = self.facelandmarker.detect_for_video(mp_image,timestamp_ms)
        return results

    def release(self):
        self.facelandmarker.close()
        print("Face Landmarker released.")
