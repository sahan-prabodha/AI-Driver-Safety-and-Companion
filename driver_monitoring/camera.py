import cv2

class Camera:

    #object initializing
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.capture = None

    # Open the Camera
    def open_camera(self):
        self.capture = cv2.VideoCapture(self.camera_index)
        if not self.capture.isOpened():
            print("Error: Unable to access the camera.")
            return False
        print("Camera Opened Successfully.")
        return True

    # Frame Capture
    def capture_frame(self):
        if self.capture is None:
            return False, None
        success, frame = self.capture.read()

        if not success:
            return False, None
        return True, frame

    # Camera Release
    def release_camera(self):
        if self.capture is not None:
            self.capture.release()
            self.capture = None

        cv2.destroyAllWindows()
        print("Camera released.")
