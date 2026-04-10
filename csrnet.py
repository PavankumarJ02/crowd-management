import cv2
import numpy as np


class LightweightDensityEstimator:
    def __init__(self, grid_cols=3, grid_rows=3):
        self.grid_cols = grid_cols
        self.grid_rows = grid_rows
        self.prev_frame_gray = None
        self.scale_factor = 50.0

    def estimate(self, frame, yolo_count):
        # Edge detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)

        edge_score = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
        texture_estimate = int(edge_score * self.scale_factor)

        if yolo_count < 5:
            return yolo_count, edges
        return int(0.6 * yolo_count + 0.4 * texture_estimate), edges
