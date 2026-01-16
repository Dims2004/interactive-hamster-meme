import cv2

class HamsterRenderer:
    def __init__(self):
        self.idle = cv2.imread("assets/hamster_idle.png", cv2.IMREAD_UNCHANGED)
        self.happy = cv2.imread("assets/hamster_happy.png", cv2.IMREAD_UNCHANGED)
        self.surprised = cv2.imread("assets/hamster_surprised.png", cv2.IMREAD_UNCHANGED)

    def get_hamster(self, state):
        if state == "open":
            return self.happy
        if state == "surprised":
            return self.surprised
        return self.idle
