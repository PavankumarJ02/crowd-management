import requests
import time
from collections import defaultdict


def visualize_trends():
    """Fetch and visualize crowd data trends from backend server"""
    histories = defaultdict(list)

    while True:
        try:
            response = requests.get("http://127.0.0.1:5000/stream_data")
            data = response.json()

            for entry in data:
                cam_id = entry.get('camera_id')
                count = entry.get('count', 0)
                
                if cam_id is not None:
                    histories[cam_id].append(count)
                    
                    # Keep only last 100 data points
                    if len(histories[cam_id]) > 100:
                        histories[cam_id].pop(0)
                    
                    print(f"Camera {cam_id}: Count={count}, Trend Length={len(histories[cam_id])}")

        except requests.exceptions.RequestException as e:
            print(f"Error connecting to server: {e}")
        
        time.sleep(2)  # Update every 2 seconds


if __name__ == '__main__':
    visualize_trends()
