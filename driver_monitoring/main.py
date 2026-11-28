import cv2

from driver_monitoring.camera import Camera
from driver_monitoring.face_detection import FaceDetector


def main():

    camera = Camera()
    face_detector = FaceDetector()

    if camera.open_camera():

        try:
            while True:

                success, frame = camera.capture_frame()

                if not success:
                    print("Unable to capture frame.")
                    break

                face = face_detector.detect_face(frame)

                if face is not None:
                    x, y, w, h = face

                    cv2.rectangle(
                        frame,
                        (x, y),
                        (x + w, y + h),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        "Face Detected",
                        (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )

                cv2.imshow("DriveSafe - Face Detection", frame)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

        finally:
            camera.release_camera()
            face_detector.release()


if __name__ == "__main__":
    main()