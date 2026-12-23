
import cv2

from driver_monitoring.camera import Camera
from driver_monitoring.face_detection import FaceDetector
from driver_monitoring.face_tracking import FaceTracker
from driver_monitoring.facial_landmarks import FacialLandmarkDetector
from driver_monitoring.eye_detection import EyeDetector
from driver_monitoring.mouth_detection import MouthDetector


def main():

    camera = Camera()
    face_detector = FaceDetector()
    face_tracker = FaceTracker()
    landmark_detector = FacialLandmarkDetector()
    eye_detector = EyeDetector()
    mouth_detector = MouthDetector()

    window_name = "DriveSafe - Driver Monitoring"

    if camera.open_camera():

        try:
            # Create a resizable camera window`
            cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
            cv2.resizeWindow(window_name, 1280, 720)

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
                        "Driver",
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

                    # Process facial landmarks
                    if results.face_landmarks:

                        face_landmarks = results.face_landmarks[0]

                        driver_height, driver_width = driver_frame.shape[:2]

                        # Eye Detection

                        eye_results = eye_detector.detect_eyes(
                            face_landmarks,
                            driver_width,
                            driver_height
                        )

                        # Retrieve eye detection results
                        right_ear = eye_results["right_eye"]["ear"]
                        left_ear = eye_results["left_eye"]["ear"]
                        overall_state = eye_results["overall_state"]

                        prolonged_closure = eye_results["prolonged_closure"]
                        closure_duration = eye_results["closure_duration"]

                        visibility_status = eye_results["visibility_status"]
                        visibility_consistency = eye_results["visibility_consistency"]
                        confirmed_visibility = visibility_consistency["confirmed_status"]

                        # Display right EAR
                        if right_ear is not None:
                            cv2.putText(
                                frame,
                                f"Right EAR: {right_ear:.2f}",
                                (20, 30),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6,
                                (255, 255, 255),
                                2
                            )

                        # Display left EAR
                        if left_ear is not None:
                            cv2.putText(
                                frame,
                                f"Left EAR: {left_ear:.2f}",
                                (20, 60),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6,
                                (255, 255, 255),
                                2
                            )

                        # Display overall eye state
                        cv2.putText(
                            frame,
                            f"Eye State: {overall_state}",
                            (20, 90),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 255, 255),
                            2
                        )

                        # Display eye visibility status
                        cv2.putText(
                            frame,
                            f"Eye Visibility: {visibility_status}",
                            (20, 120),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 255, 255),
                            2
                        )

                        # Display confirmed eye visibility
                        if confirmed_visibility is not None:
                            cv2.putText(
                                frame,
                                f"Confirmed Visibility: {confirmed_visibility}",
                                (20, 180),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6,
                                (255, 255, 0),
                                2
                            )

                        # Display prolonged eye closure status
                        if prolonged_closure:

                            cv2.putText(
                                frame,
                                "PROLONGED EYE CLOSURE",
                                (20, 150),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.7,
                                (0, 0, 255),
                                2
                            )

                        else:

                            cv2.putText(
                                frame,
                                f"Closure Duration: {closure_duration:.2f}s",
                                (20, 150),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6,
                                (255, 255, 255),
                                2
                            )

                        # Mouth Detection

                        mouth_results = mouth_detector.detect_yawning_status(
                            face_landmarks,
                            driver_width,
                            driver_height
                        )

                        # Retrieve mouth detection results
                        mar = mouth_results["mar"]
                        mouth_state = mouth_results["mouth_state"]
                        is_yawning = mouth_results["is_yawning"]
                        open_duration = mouth_results["open_duration"]

                        # Display MAR
                        if mar is not None:

                            cv2.putText(
                                frame,
                                f"MAR: {mar:.2f}",
                                (20, 210),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6,
                                (255, 255, 255),
                                2
                            )

                        # Display mouth state
                        cv2.putText(
                            frame,
                            f"Mouth State: {mouth_state}",
                            (20, 240),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 255, 255),
                            2
                        )

                        # Display yawning status
                        if is_yawning:

                            cv2.putText(
                                frame,
                                "YAWNING DETECTED",
                                (20, 270),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.7,
                                (0, 0, 255),
                                2
                            )

                        else:

                            cv2.putText(
                                frame,
                                f"Mouth Open Duration: {open_duration:.2f}s",
                                (20, 270),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6,
                                (255, 255, 255),
                                2
                            )

                        # Draw Facial Landmarks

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

                    else:
                        # Reset detectors when facial landmarks are unavailable
                        eye_detector.reset()
                        mouth_detector.reset()

                else:
                    # Reset detectors when the selected driver is unavailable
                    eye_detector.reset()
                    mouth_detector.reset()

                # Display camera feed
                cv2.imshow(window_name, frame)

                # Exit when Q is pressed
                key = cv2.waitKey(1) & 0xFF

                if key == ord('q') or key == ord('Q'):
                    break

        finally:
            camera.release_camera()
            face_detector.release()
            landmark_detector.release()


if __name__ == "__main__":
    main()
