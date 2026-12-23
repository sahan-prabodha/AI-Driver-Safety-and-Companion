import time
import numpy as np

class EyeDetector:

    def __init__(self):
        self.ear_threshold = 0.25
        self.eye_closure_duration_threshold = 1.5
        self.eye_closure_start_time = None
        self.right_eye_indices = [33, 160, 158, 133, 153, 144]
        self.left_eye_indices = [362, 385, 387, 263, 373, 380]
        self.visibility_confirmation_frames = 3
        self.previous_visibility_status = None
        self.visibility_status_count = 0


    def calculate_ear(self,eye_points):
        p1,p2,p3,p4,p5,p6 = eye_points

        vertical_1 = np.linalg.norm(p2-p6)
        vertical_2 = np.linalg.norm(p3-p5)

        horizontal =np.linalg.norm(p1-p4)
        if horizontal==0:
            return None

        ear = (vertical_1 + vertical_2) / (2.0 * horizontal)
        return ear


    def get_eye_state(self,ear):

        if ear <= self.ear_threshold:
            return "CLOSED"

        return "OPEN"


    def are_landmarks_valid(self,eye_points):

        if eye_points is None:
            return False
        if len(eye_points) != 6:
            return False

        for point in eye_points:
            if len(point) != 3:
                return False
            if not np.all(np.isfinite(point)):
                return False

        return True


    def detect_eye(self,eye_points,extraction_status):
        if extraction_status != "AVAILABLE":
            return None, "UNKNOWN", extraction_status

        if not self.are_landmarks_valid(eye_points):
            return None, "UNKNOWN", "UNRELIABLE"

        ear = self.calculate_ear(eye_points)

        if ear is None:
            return None, "UNKNOWN", "UNRELIABLE"
        eye_state = self.get_eye_state(ear)

        return ear, eye_state, "AVAILABLE"


    def extract_eye_points(self, face_landmarks, eye_indices, image_width, image_height):
        if face_landmarks is None:
            return None, "UNAVAILABLE"

        eye_points = []
        try:
            for index in eye_indices:
                if index >= len(face_landmarks):
                    return None, "UNRELIABLE"
                landmarks = face_landmarks[index]

                x = landmarks.x * image_width
                y = landmarks.y * image_height
                z = landmarks.z * image_width

                eye_points.append(np.array([x,y,z]))
        except (AttributeError, TypeError, IndexError,ValueError):
            return None, "UNRELIABLE"

        return eye_points, "AVAILABLE"


    def get_overall_eye_state(self, left_eye_state, right_eye_state):

        if left_eye_state == "UNKNOWN" or right_eye_state == "UNKNOWN":
            return "UNKNOWN"

        if left_eye_state == right_eye_state:
            return left_eye_state

        return "PARTIALLY_CLOSED"


    def get_visibility_status(self, left_visibility, right_visibility):
        left_available = left_visibility == "AVAILABLE"
        right_available = right_visibility == "AVAILABLE"

        if left_available and right_available:
            return "AVAILABLE"

        if left_available or right_available:
            return "PARTIAL"

        if left_visibility == "UNRELIABLE" or right_visibility == "UNRELIABLE":
            return "UNRELIABLE"

        return "UNAVAILABLE"



    def update_visibility_consistency(self, visibility_status):

        if visibility_status == self.previous_visibility_status:
            self.visibility_status_count += 1

        else:
            self.previous_visibility_status = visibility_status
            self.visibility_status_count = 1

        confirmed = self.visibility_status_count >= self.visibility_confirmation_frames

        return {
            "confirmed" : confirmed,
            "consecutive_frames" : self.visibility_status_count,
            "confirmed_status" : visibility_status if confirmed else None
        }


    def  detect_prolonged_closure(self,overall_state,current_time):

        if overall_state == "CLOSED":
            if self.eye_closure_start_time is None:
                self.eye_closure_start_time = current_time

            closure_duration = current_time - self.eye_closure_start_time

            if closure_duration >= self.eye_closure_duration_threshold:
                return True, closure_duration

            return False,closure_duration

        else:
            self.eye_closure_start_time = None
            return False,0.0



    def detect_eyes(self, face_landmarks, image_width, image_height):

        right_eye_points, right_extraction_status = self.extract_eye_points(face_landmarks, self.right_eye_indices, image_width, image_height)

        left_eye_points, left_extraction_status = self.extract_eye_points(face_landmarks, self.left_eye_indices, image_width, image_height)

        right_ear, right_eye_state, right_visibility = self.detect_eye(right_eye_points, right_extraction_status)
        left_ear, left_eye_state, left_visibility = self.detect_eye(left_eye_points, left_extraction_status)

        visibility_status = self.get_visibility_status(left_visibility,right_visibility)
        overall_state = self.get_overall_eye_state(left_eye_state, right_eye_state)
        visibility_consistency = self.update_visibility_consistency(visibility_status)

        current_time = time.monotonic()

        prolonged_closure, closure_duration = self.detect_prolonged_closure(overall_state, current_time)

        return {
            "right_eye" : {
                "ear" : right_ear,
                "state" : right_eye_state,
                "landmarks_available": right_visibility == "AVAILABLE",
                "visibility": right_visibility
            },
            "left_eye" : {
                "ear" : left_ear,
                "state" : left_eye_state,
                "landmarks_available": left_visibility == "AVAILABLE",
                "visibility": left_visibility
            },
            "visibility_status": visibility_status,
            "visibility_consistency": visibility_consistency,
            "overall_state" : overall_state,
            "prolonged_closure" : prolonged_closure,
            "closure_duration" : closure_duration
        }

    def reset(self):
        self.eye_closure_start_time = None
        self.previous_visibility_status = None
        self.visibility_status_count = 0