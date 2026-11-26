# Press q to exit for now
import cv2

cap = cv2.VideoCapture(0)yy

if not cap.isOpened():
    print("Cannot access webcam!")
    exit()

print("OpenCV webcam test successful!")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read camera frame!")
        break


    cv2.imshow("OpenCV Webcam Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

