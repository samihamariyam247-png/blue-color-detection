import cv2
import numpy as np

# Start webcam
cap = cv2.VideoCapture(0)

count = 0
inside = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Draw box (ROI)
    cv2.rectangle(frame, (200, 150), (400, 350), (0, 255, 0), 2)

    # Convert to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # BLUE color range
    lower_blue = np.array([100, 150, 0])
    upper_blue = np.array([140, 255, 255])

    # Mask for blue
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # Check inside box
    roi = mask[150:350, 200:400]

    # Detection logic
    if cv2.countNonZero(roi) > 500:
        if not inside:
            count += 1
            inside = True
    else:
        inside = False

    # Show count
    cv2.putText(frame, "Count: " + str(count), (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    # Show video
    cv2.imshow("Camera", frame)

    # Press q to exit
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()