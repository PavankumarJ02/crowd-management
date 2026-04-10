import cv2
import numpy as np


def draw_frame(result, frame):
    """
    Draw detection results on the video frame.
    
    Args:
        result: Detection result object from YOLO
        frame: Current video frame
        
    Returns:
        Canvas with drawn detections
    """
    canvas = cv2.resize(frame, (640, 360))

    if hasattr(result, 'boxes'):
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
            cv2.rectangle(canvas, (int(x1), int(y1)), 
                          (int(x2), int(y2)), (0, 255, 0), 1)

    return canvas


def draw_status_panel(frame, camera_id, count, status, risk_level):
    """
    Draw status information panel on frame.
    
    Args:
        frame: Video frame
        camera_id: Camera identifier
        count: Number of people detected
        status: Current status string
        risk_level: Risk level (NORMAL, WARNING, CRITICAL)
        
    Returns:
        Frame with status panel
    """
    # Define colors for different risk levels
    color_map = {
        "NORMAL": (0, 255, 0),      # Green
        "WARNING": (0, 165, 255),   # Orange
        "CRITICAL": (0, 0, 255)     # Red
    }
    
    color = color_map.get(risk_level, (255, 255, 255))
    
    # Draw background panel
    cv2.rectangle(frame, (10, 10), (300, 100), (0, 0, 0), -1)
    
    # Draw text
    cv2.putText(frame, f"Camera {camera_id}", (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.putText(frame, f"Count: {count}", (20, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cv2.putText(frame, f"Status: {status}", (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    
    return frame
