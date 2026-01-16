import mediapipe as mp

mp_face = mp.solutions.face_mesh

class FaceGesture:
    def __init__(self):
        self.face_mesh = mp_face.FaceMesh(refine_landmarks=True)

    def detect(self, frame_rgb):
        results = self.face_mesh.process(frame_rgb)
        if not results.multi_face_landmarks:
            return "neutral"

        landmarks = results.multi_face_landmarks[0].landmark

        upper_lip = landmarks[13].y
        lower_lip = landmarks[14].y
        mouth_open = abs(lower_lip - upper_lip)

        if mouth_open > 0.04:
            return "surprised"
        return "neutral"
