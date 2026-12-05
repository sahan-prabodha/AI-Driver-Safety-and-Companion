
import cv2

from driver_monitoring.camera import Camera
from driver_monitoring.face_detection import FaceDetector
from driver_monitoring.face_tracking import FaceTracker
from driver_monitoring.facial_landmarks import FacialLandmarkDetector


def main():

    camera = Camera()
    face_detector = FaceDetector()
    face_tracker = FaceTracker()
    landmark_detector = FacialLandmarkDetector()

    if camera.open_camera():

        try:
            while True:

                success, frame = camera.capture_frame()

                if not success:
                    print("Unable to capture frame.")
                    break

                # Detect all faces
                faces = face_detector.detect_faces(frame)

                # Select the initial driver
                if face_tracker.get_driver_face() is None and faces:

                    closest_face = max(
                        faces,
                        key=lambda face: face[2] * face[3]
                    )

                    face_tracker.select_driver(closest_face)

                # Track the selected driver
                driver_face = face_tracker.update_tracking(faces)

                if driver_face is not None:

                    x, y, w, h = driver_face

                    # Draw driver bounding box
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

                    # Extract selected driver's face region
                    driver_frame = frame[y:y+h, x:x+w]

                    # Generate timestamp in milliseconds
                    timestamp_ms = int(
                        cv2.getTickCount() * 1000 / cv2.getTickFrequency()
                    )

                    # Detect facial landmarks
                    results = landmark_detector.detect_landmarks(
                        driver_frame,
                        timestamp_ms
                    )

                    # Draw facial landmarks
                    if results.face_landmarks:

                        for face_landmarks in results.face_landmarks:

                            for landmark in face_landmarks:

                                landmark_x = x + int(landmark.x * w)
                                landmark_y = y + int(landmark.y * h)

                                cv2.circle(
                                    frame,
                                    (landmark_x, landmark_y),
                                    1,
                                    (0, 255, 255),
                                    -1
                                )

                cv2.imshow("DriveSafe - Driver Monitoring", frame)

                if cv2.waitKey(1) & 0xFF == ord('q') or cv2.waitKey(1) & 0xFF == ord('Q'):
                    break

        finally:
            camera.release_camera()
            face_detector.release()
            landmark_detector.release()


if __name__ == "__main__":
    main()
