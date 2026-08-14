import cv2
from fer.fer import FER

# Initialize camera
cap = cv2.VideoCapture(0)

# Initialize FER detectorimport cv2
from fer.fer import FER

# Initialize camera
cap = cv2.VideoCapture(0)

# Initialize FER detector
emotion_detector = FER(mtcnn=True)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to access camera.")
        break

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces and emotions
    emotions = emotion_detector.detect_emotions(rgb_frame)

    for face in emotions:
        x, y, w, h = face["box"]

        emotion, score = emotion_detector.top_emotion(
            rgb_frame[y:y + h, x:x + w]
        )

        # Draw face rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Display emotion
        if emotion:
            label = f"{emotion}: {score:.2f}"

            cv2.putText(
                frame,
                label,
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

    # Display camera
    cv2.imshow("Facial Emotion Detection - Press Q to Exit", frame)

    # Press Q to stop
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release camera and close windows
cap.release()
cv2.destroyAllWindows()

print("Program stopped successfully.")
emotion_detector = FER(mtcnn=True)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to access camera.")
        break

    # FER expects RGB images
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces and emotions
    emotions = emotion_detector.detect_emotions(rgb_frame)

    for face in emotions:
        x, y, w, h = face["box"]

        # Get emotion with highest confidence
        emotion, score = emotion_detector.top_emotion(
            rgb_frame[y:y + h, x:x + w]
        )

        # Draw face rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Display emotion
        if emotion:
            label = f"{emotion}: {score:.2f}"

            cv2.putText(
                frame,
                label,
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

    # Display result
    cv2.imshow("Facial Emotion Detection", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()