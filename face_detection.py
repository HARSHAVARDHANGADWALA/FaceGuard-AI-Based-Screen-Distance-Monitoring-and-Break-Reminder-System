import cv2
import mediapipe as mp
    
from distance import calculate_distance, get_status
from timer import ScreenTimer
from reminder import show_warning

# -----------------------------
# MediaPipe
# -----------------------------
mp_face = mp.solutions.face_detection

face_detector = mp_face.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

# -----------------------------
# Camera
# -----------------------------
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

# -----------------------------
# Timer
# -----------------------------
screen_timer = ScreenTimer()

# -----------------------------
# Notification
# -----------------------------
notification_shown = False
# Break reminder
BREAK_TIME = 10      # 10 seconds for testing
next_break = BREAK_TIME

while True:

    success, frame = cap.read()

    if not success:
        break

    # Mirror Effect
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_detector.process(rgb)

    if results.detections:

        screen_timer.start()

        h, w, _ = frame.shape

        for detection in results.detections:

            bbox = detection.location_data.relative_bounding_box

            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            width = int(bbox.width * w)
            height = int(bbox.height * h)

            x = max(0, x)
            y = max(0, y)

            distance = calculate_distance(width)

            status = get_status(distance)

            if status == "Safe":
                color = (0, 255, 0)

            elif status == "Too Close":
                color = (0, 0, 255)

            else:
                color = (0, 255, 255)

            # Notification only once
            if status == "Too Close":

                if not notification_shown:

                    show_warning(
                        "FaceGuard",
                        "You are too close to the screen!"
                    )

                    notification_shown = True

            else:

                notification_shown = False

            cv2.rectangle(
                frame,
                (x, y),
                (x + width, y + height),
                color,
                2
            )

            cv2.putText(
                frame,
                f"Distance: {distance:.1f} cm",
                (x, y + height + 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Status: {status}",
                (x, y + height + 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )

    else:

        screen_timer.stop()
        notification_shown = False

    cv2.putText(
        frame,
        f"Screen Time : {screen_timer.get_formatted_time()}",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )
    # Break Reminder
    if screen_timer.get_time() >= next_break:

        show_warning(
            "☕ FaceGuard",
            "Time to take a break!\nLook away from the screen for 20 seconds."
        )

        next_break += BREAK_TIME

    cv2.imshow("FaceGuard", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()