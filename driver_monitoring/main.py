import cv2

from driver_monitoring.camera import Camera
from driver_monitoring.face_detection import FaceDetector
from driver_monitoring.face_tracking import FaceTracker


def main():

    camera = Camera()
    face_detector = FaceDetector()
    face_tracker = FaceTracker()

    if camera.open_camera():

        try:
            while True:

                success, frame = camera.capture_frame()

                if not success:
                    print("Unable to capture frame.")
                    break

                faces = face_detector.detect_faces(frame)

                # Select the initial driver
                if face_tracker.get_driver_face() is None and faces:

                    closest_face = max(
                        faces,
                        key=lambda face: face[2] * face[3]
                    )

                    face_tracker.select_driver(closest_face)

                # Get the selected driver's face
                driver_face = face_tracker.update_tracking(faces)

                if driver_face is not None:

                    x, y, w, h = driver_face

                    cv2.rectangle(
                        frame,
                        (x, y),
                        (x + w, y + h),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        "Selected Driver",
                        (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )

                cv2.imshow("DriveSafe - Driver Tracking", frame)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

        finally:
            camera.release_camera()
            face_detector.release()


if __name__ == "__main__":
    main()