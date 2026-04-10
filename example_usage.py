"""
Example usage script for the crowd management system API
"""

import requests
import json
import time


def example_post_camera_data():
    """Example: Post camera detection data to the server"""
    print("\n=== Posting Camera Data ===")
    
    camera_data = {
        "camera_id": 0,
        "count": 45,
        "density": 0.65,
        "risk": "WARNING",
        "trend": "INCREASING",
        "timestamp": time.time()
    }
    
    try:
        response = requests.post(
            "http://127.0.0.1:5000/update",
            json=camera_data
        )
        print(f"Post Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error posting data: {e}")


def example_get_stream_data():
    """Example: Get all camera stream data from the server"""
    print("\n=== Getting Stream Data ===")
    
    try:
        response = requests.get("http://127.0.0.1:5000/stream_data")
        data = response.json()
        print(f"Retrieved {len(data)} camera data streams")
        for item in data:
            print(json.dumps(item, indent=2))
    except Exception as e:
        print(f"Error getting stream data: {e}")


def continuous_monitoring():
    """Example: Continuous monitoring of camera feeds"""
    print("\n=== Continuous Monitoring (Press Ctrl+C to stop) ===")
    
    try:
        while True:
            # Simulate camera data updates
            for camera_id in range(4):
                data = {
                    "camera_id": camera_id,
                    "count": 20 + camera_id * 10,
                    "density": 0.3 + camera_id * 0.15,
                    "risk": ["NORMAL", "NORMAL", "WARNING", "CRITICAL"][camera_id],
                    "timestamp": time.time()
                }
                requests.post("http://127.0.0.1:5000/update", json=data)
            
            # Retrieve and display
            response = requests.get("http://127.0.0.1:5000/stream_data")
            data = response.json()
            
            print(f"\n[{time.strftime('%H:%M:%S')}] Status: {len(data)} cameras active")
            for cam in data:
                risk = cam.get('risk', 'UNKNOWN')
                count = cam.get('count', 0)
                print(f"  Camera {cam['camera_id']}: {count} people - {risk}")
            
            time.sleep(5)
    
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == '__main__':
    print("Crowd Management System - API Examples")
    print("Make sure Flask server is running on http://127.0.0.1:5000")
    
    # Example 1: Post data
    example_post_camera_data()
    
    # Example 2: Get data
    example_get_stream_data()
    
    # Example 3: Continuous monitoring
    # Uncomment to run:
    # continuous_monitoring()
