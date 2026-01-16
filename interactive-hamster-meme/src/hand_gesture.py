import mediapipe as mp

mp_hands = mp.solutions.hands

class HandGesture:
    def __init__(self):
        self.hands = mp_hands.Hands(max_num_hands=1)

    def detect(self, frame_rgb):
        results = self.hands.process(frame_rgb)
        if not results.multi_hand_landmarks:
            return "none"

        hand = results.multi_hand_landmarks[0]
        finger_tip = hand.landmark[8].y
        finger_base = hand.landmark[6].y

        if finger_tip < finger_base:
            return "open"
        return "fist"
