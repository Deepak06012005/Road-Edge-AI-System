import cv2

class PerceptionAgent:
    def __init__(self, source=0):
        # 0 is your webcam. 
        self.cap = cv2.VideoCapture(source)
        
    def get_clean_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        
        # 1. RESIZE: Models like YOLOv5 need 640x640 [cite: 434]
        resized = cv2.resize(frame, (640, 640))
        
        # 2. NOISE REDUCTION: Helps distinguish potholes from shadows [cite: 384]
        clean_frame = cv2.GaussianBlur(resized, (5, 5), 0)
        
        return clean_frame

if __name__ == "__main__":
    print("Agent Active. Press 'q' to stop.")
    agent = PerceptionAgent()
    while True:
        frame = agent.get_clean_frame()
        if frame is not None:
            cv2.imshow("Perception Agent - Clean Feed", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cv2.destroyAllWindows()