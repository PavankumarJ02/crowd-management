import threading
import cv2


class CameraDetector(threading.Thread):
    def __init__(self, camera_id, source, model):
        super().__init__()
        self.camera_id = camera_id
        self.source = source
        self.model = model
        self.cap = cv2.VideoCapture(source)
        self.frame = None
        self.result = None
        self._running = True

    def run(self):
        while self._running:
            ret, frame = self.cap.read()
            if not ret:
                continue

            results = self.model.predict(frame, imgsz=320, stream=True)

            for res in results:
                self.result = res

            self.frame = frame

    def stop(self):
        """Stop the detector thread"""
        self._running = False
        if self.cap:
            self.cap.release()
