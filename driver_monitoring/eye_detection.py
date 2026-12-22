import time
import numpy as np

class EyeDetector:

    def __init__(self):
        self.ear_threshold = 0.25
        self.eye_closure_duration_threshold = 1.5
        self.eye_closure_start_time = None
        self.right_eye_indices = [33, 160, 158, 133, 153, 144]
        self.left_eye_indices = [362, 385, 387, 263, 373, 380]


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


    def detect_eye(self,eye_points):

        if not self.are_landmarks_valid(eye_points):
            return None, "UNAVAILABLE"

        ear = self.calculate_ear(eye_points)
        if ear is None:
            return None, "UNAVAILABLE"
        eye_state = self.get_eye_state(ear)

        return ear, eye_state


    def extract_eye_points(self, face_landmarks, eye_indices, image_width, image_height):
        eye_points = []

        for index in eye_indices:
            landmarks = face_landmarks[index]

            x = landmarks.x * image_width
            y = landmarks.y * image_height
            z = landmarks.z * image_width

            eye_points.append(np.array([x,y,z]))

        return eye_points



    def get_overall_eye_state(self, left_eye_state, right_eye_state):

        if left_eye_state == "UNAVAILABLE" and right_eye_state == "UNAVAILABLE":
            return "UNAVAILABLE"

        if left_eye_state == "UNAVAILABLE":
            return right_eye_state + " (PARTIAL DATA)"

        if right_eye_state == "UNAVAILABLE":
            return left_eye_state + " (PARTIAL DATA)"

        if left_eye_state == right_eye_state:
            return left_eye_state

        return "PARTIALLY_CLOSED"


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

        # Extracting right eye coordinates
        right_eye_points = self.extract_eye_points(face_landmarks, self.right_eye_indices, image_width, image_height)

        # Extracting left eye coordinates
        left_eye_points = self.extract_eye_points(face_landmarks, self.left_eye_indices, image_width, image_height)

        right_ear, right_eye_state = self.detect_eye(right_eye_points)
        left_ear, left_eye_state = self.detect_eye(left_eye_points)
        #temp
        print(f"Right 3D EAR: {right_ear}, Left 3D EAR: {left_ear}")
        overall_state = self.get_overall_eye_state(left_eye_state, right_eye_state)

        current_time = time.monotonic()

        prolonged_closure, closure_duration = self.detect_prolonged_closure(overall_state, current_time)

        return {
            "right_eye" : {
                "ear" : right_ear,
                "state" : right_eye_state
            },
            "left_eye" : {
                "ear" : left_ear,
                "state" : left_eye_state
            },
            "overall_state" : overall_state,
            "prolonged_closure" : prolonged_closure,
            "closure_duration" : closure_duration
        }

    def reset(self):
        self.eye_closure_start_time = None