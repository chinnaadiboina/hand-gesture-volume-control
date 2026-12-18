import math
import numpy as np


def target(points):
    palm = math.dist(points[0], points[9])
    if palm < 35:
        return None
    ratio = math.dist(points[4], points[8]) / palm
    return float(np.clip((ratio - .15) / 1.25, 0, 1))


def main():
    import cv2
    import mediapipe as mp
    from ctypes import cast, POINTER
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

    device = AudioUtilities.GetSpeakers()
    interface = device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    audio = cast(interface, POINTER(IAudioEndpointVolume))
    camera = cv2.VideoCapture(0)
    active = False
    try:
        with mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=.75,
                                      min_tracking_confidence=.7) as tracker:
            while True:
                ok, frame = camera.read()
                if not ok:
                    raise RuntimeError("Check Windows camera permissions and close other camera apps.")
                frame = cv2.flip(frame, 1)
                h, w = frame.shape[:2]
                hands = tracker.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                current = audio.GetMasterVolumeLevelScalar()
                goal = None
                if hands.multi_hand_landmarks:
                    hand = hands.multi_hand_landmarks[0]
                    pts = [(int(p.x*w), int(p.y*h)) for p in hand.landmark]
                    goal = target(pts)
                    mp.solutions.drawing_utils.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                    cv2.line(frame, pts[4], pts[8], (0, 210, 255), 4)
                if goal is None:
                    active = False
                elif active and abs(goal-current) > .005:
                    audio.SetMasterVolumeLevelScalar(float(current + np.clip(goal-current, -.01, .01)), None)
                status = "LIVE" if active else "Paused"
                preview = "Show palm" if goal is None else f"Target {goal:.0%}"
                cv2.rectangle(frame, (0, 0), (w, 65), (32, 28, 20), -1)
                for i, line in enumerate([f"{status}   Volume {current:.0%}   {preview}", "Space: toggle     Q: quit"]):
                    cv2.putText(frame, line, (12, 25+i*28), 0, .62, (255, 255, 255), 1, cv2.LINE_AA)
                cv2.imshow("Gesture volume", frame)
                key = cv2.waitKey(1) & 255
                if key in (27, ord('q')):
                    break
                if key == 32 and goal is not None:
                    active = not active
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
