

class FaceTracker:

    def __init__(self):
        self.driver_face = None

    def select_driver(self,face):
        if self.driver_face is None:
            self.driver_face = face
            return True
        return False

    def get_driver_face(self):
        return self.driver_face

    def update_tracking(self, faces):

        if self.driver_face is None or not faces:
            return None

        previous_x, previous_y, previous_w, previous_h = self.driver_face

        previous_center_x = previous_x + previous_w / 2
        previous_center_y = previous_y + previous_h / 2

        max_distance = max(previous_w, previous_h) * 0.75

        best_match = None
        min_distance = float('inf')

        for face in faces:

            x, y, w, h = face

            center_x = x + w / 2
            center_y = y + h / 2

            distance = (
                               (center_x - previous_center_x) ** 2 +
                               (center_y - previous_center_y) ** 2
                       ) ** 0.5

            if distance < min_distance and distance <= max_distance:

                min_distance = distance
                best_match = face

        if best_match is not None:
            self.driver_face = best_match
            return best_match

        return None