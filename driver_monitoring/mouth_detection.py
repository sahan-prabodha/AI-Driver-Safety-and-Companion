import numpy as np
import time


class MouthDetector:

    def __init__(self):
        self.mar_threshold = 0.5
        self.yawn_duration_threshold = 1.5
        self.yawn_start_time = None
        self.mouth_indices = [78, 81, 13, 311, 308, 402, 14, 178]
        self.mar_history = []
        self.mar_history_size = 3


    def calculate_mar(self,mouth_points):

        p1,p2,p3,p4,p5,p6,p7,p8 = mouth_points

        vertical_1 = np.linalg.norm(p2 - p8)
        vertical_2 = np.linalg.norm(p3 - p7)
        vertical_3 = np.linalg.norm(p4 - p6)

        horizontal = np.linalg.norm(p1 - p5)

        if horizontal == 0:
            return None

        mar = (vertical_1 + vertical_2 + vertical_3) / (3.0 * horizontal)
        return mar


    def smooth_mar(self,mar):
        self.mar_history.append(mar)
        if len(self.mar_history) > self.mar_history_size:
            self.mar_history.pop(0)

        smoothed_mar = np.mean(self.mar_history)
        return smoothed_mar


    def get_mouth_state(self,mar):
        if mar is None:
            return "UNAVAILABLE"
        if mar >= self.mar_threshold:
            return "OPEN"
        return "CLOSED"


    def are_coordinates_valid(self, mouth_points, image_width, image_height):
        for point in mouth_points:
            x, y, z = point

            if x < 0 or x >= image_width:
                return False

            if y < 0 or y >= image_height:
                return False

        return True


    def are_landmarks_valid(self,mouth_points,image_width, image_height):

        if mouth_points is None:
            return False
        if len(mouth_points) != 8:
            return False

        for point in mouth_points:
            if len(point) != 3:
                return False
            if not np.all(np.isfinite(point)):
                return False

        if not self.are_coordinates_valid(mouth_points,image_width,image_height):
            return False
        return True


    def detect_mouth(self,mouth_points,image_width,image_height):

        if not self.are_landmarks_valid(mouth_points,image_width,image_height):
            self.mar_history.clear()
            return None, "UNAVAILABLE"

        mar = self.calculate_mar(mouth_points)

        if mar is None:
            self.mar_history.clear()
            return None, "UNAVAILABLE"

        mar = self.smooth_mar(mar)

        mouth_state = self.get_mouth_state(mar)

        return mar,mouth_state


    def extract_mouth_points(self, face_landmarks, image_width, image_height):
        mouth_points = []

        for index in self.mouth_indices:
            landmarks = face_landmarks[index]

            x = landmarks.x * image_width
            y = landmarks.y * image_height
            z = landmarks.z * image_width
            mouth_points.append(np.array([x,y,z]))

        return mouth_points


    def detect_yawning(self, mouth_state):
        current_time = time.monotonic()

        if mouth_state == "OPEN":
            if self.yawn_start_time is None:
                self.yawn_start_time = current_time

            open_duration = current_time - self.yawn_start_time

            if open_duration >= self.yawn_duration_threshold:
                return True, open_duration

            return False,open_duration

        else:
            self.yawn_start_time = None
            return False, 0.0



    def detect_yawning_status(self,face_landmarks,image_width,image_height):

        if face_landmarks is None or len(face_landmarks) <= max(self.mouth_indices):
            self.mar_history.clear()
            self.yawn_start_time = None

            return {
                "mar" : None,
                "mouth_state" : "UNAVAILABLE",
                "is_yawning" : False,
                "open_duration" : 0.0
            }

        mouth_points = self.extract_mouth_points(face_landmarks,image_width,image_height)

        mar, mouth_state = self.detect_mouth(mouth_points,image_width,image_height)
        is_yawning, open_duration = self.detect_yawning(mouth_state)

        return {
            "mar" : mar,
            "mouth_state" : mouth_state,
            "is_yawning" : is_yawning,
            "open_duration" : open_duration
        }


    def reset(self):
        self.yawn_start_time = None
        self.mar_history.clear()