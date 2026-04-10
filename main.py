from ultralytics import YOLO
from detector import CameraDetector
from config import GlobalConfig
import time


def main():
    """Main execution function for crowd management system"""
    sources = ["vid1.mp4", "vid2.mp4", "vid3.mp4", "vid4.mp4"]
    
    # Load YOLO model
    model = YOLO(GlobalConfig.MODEL_PATH)

    # Create and start detector threads for each camera
    detectors = [CameraDetector(i, src, model) for i, src in enumerate(sources)]
    for d in detectors:
        d.start()

    try:
        while True:
            for d in detectors:
                if d.frame is not None and d.result is not None:
                    count = len(d.result.boxes)
                    print(f"Camera {d.camera_id}: {count} people")
            
            time.sleep(1)  # Prevent busy waiting
    
    except KeyboardInterrupt:
        print("Shutting down detectors...")
        for d in detectors:
            d.stop()
            d.join(timeout=5)


if __name__ == '__main__':
    main()
