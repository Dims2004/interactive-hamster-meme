import cv2
from camera import get_camera
from face_gesture import FaceGesture
from hand_gesture import HandGesture
from hamster_renderer import HamsterRenderer

cap = get_camera()
face = FaceGesture()
hand = HandGesture()
hamster = HamsterRenderer()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_state = face.detect(rgb)
    hand_state = hand.detect(rgb)

    hamster_img = hamster.get_hamster(
        face_state if face_state != "neutral" else hand_state
    )

    if hamster_img is not None:
        fh, fw, _ = frame.shape

        # ukuran hamster aman (tidak melebihi frame)
        max_w = min(200, fw - 40)
        max_h = min(200, fh - 40)

        hamster_resized = cv2.resize(hamster_img, (max_w, max_h))

        frame[20:20 + max_h, 20:20 + max_w] = hamster_resized[:, :, :3]

    cv2.putText(
        frame,
        f"Face: {face_state} | Hand: {hand_state}",
        (10, frame.shape[0] - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.imshow("Interactive Hamster Meme 🐹", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
