import cv2

VIDEO_PATH = "vid2.mp4" 
points = []

def click_event(event, x, y, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append([x, y])
        cv2.circle(img, (x, y), 5, (0, 255, 0), -1)
        cv2.putText(img, f"({x}, {y})", (x + 10, y + 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        cv2.imshow("Calibration", img)

        print(f"Point {len(points)}: [{x}, {y}]")

        if len(points) == 4:
            print("\n--- COPY THESE INTO config.py ---")
            print(f"\"ground_points\": {points}")
            print("----------------------------------")

cap = cv2.VideoCapture(VIDEO_PATH)
success, img = cap.read()
cap.release()

if not success:
    print("Error: Could not open video file.")
    exit()

cv2.imshow("Calibration", img)
cv2.setMouseCallback("Calibration", click_event)

cv2.waitKey(0)
cv2.destroyAllWindows()
