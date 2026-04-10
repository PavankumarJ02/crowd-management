# Crowd Management System

A Python backend server for real-time crowd density monitoring and analysis using YOLO object detection, DeepSORT tracking, and CSRNet density estimation.

## Project Structure

```
crowd-management/
├── app.py                 # Flask API server
├── config.py             # Configuration and profiles
├── coordinates.py        # Camera calibration tool
├── csrnet.py            # Crowd density estimation
├── deep_sort.py         # Object tracking
├── detector.py          # Camera detection threads
├── fusion.py            # Decision fusion engine
├── main.py              # Main execution script
├── trend_graph.py       # Trend visualization
├── visualizer.py        # Visualization dashboard
└── requirements.txt     # Python dependencies
```

## Installation

1. **Clone or create the project directory:**
```bash
cd "c:\Users\Pavan Kumar J\OneDrive\Documents\CODING FILE\crowd-management"
```

2. **Create a Python virtual environment:**
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On Linux/Mac
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Download YOLOv8 model:**
The model will be automatically downloaded on first run, or manually:
```bash
python -c "from ultralytics import YOLO; YOLO('yolov8m.pt')"
```

## Usage

### 1. Start the Flask Backend Server

```bash
python app.py
```

The server will run on `http://localhost:5000`

**Available endpoints:**
- `POST /update` - Update camera data
- `GET /stream_data` - Get all camera data streams

### 2. Run Camera Detection

```bash
python main.py
```

This will start detection threads for all configured cameras.

### 3. Camera Calibration

```bash
python coordinates.py
```

Click on 4 points in the video to calibrate the camera view. The coordinates will be printed for copying into `config.py`.

### 4. Visualize Trends

```bash
python trend_graph.py
```

Fetches and displays crowd data trends from the backend server.

## Configuration

Edit `config.py` to:
- Change YOLO model path and confidence thresholds
- Add/modify camera profiles
- Adjust Fruin Level of Service thresholds
- Configure ESP32 camera URL

## Key Components

### FruinLoS (config.py)
Level of Service classification based on crowd density:
- **NORMAL** (< 0.43): LoS A/B - Free flow
- **WARNING** (0.43-1.08): LoS C/D - Restricted
- **CRITICAL** (>= 1.08): LoS E/F - Danger/Extreme

### CameraDetector (detector.py)
Multi-threaded detection engine that:
- Captures frames from video sources
- Runs YOLO inference
- Updates detection results in real-time

### FusionEngine (fusion.py)
Combines multiple signals:
- Risk assessment
- Trend analysis
- Object counts
- Generates recommendations

### LightweightDensityEstimator (csrnet.py)
Estimates crowd density using:
- Edge detection
- Texture analysis
- YOLO detection fusion

## API Usage Example

```python
import requests

# Send camera data
data = {
    "camera_id": 0,
    "count": 45,
    "density": 0.65,
    "risk": "WARNING"
}
response = requests.post("http://localhost:5000/update", json=data)

# Get all data
response = requests.get("http://localhost:5000/stream_data")
print(response.json())
```

## Performance Requirements

- **GPU**: CUDA-capable GPU recommended (RTX 2060 or better)
- **CPU**: Multi-core processor (Intel i7/i9 or AMD Ryzen 7)
- **RAM**: 8GB minimum, 16GB recommended
- **Storage**: 2GB for models and dependencies

## Hardware Support

- **Primary**: CUDA GPU (Optimal)
- **Fallback**: CPU (Slower, but functional)
- **ESP32**: IP camera support for edge computing

## Troubleshooting

**Issue**: CUDA not detected
```bash
# Force CPU mode in config.py
DEVICE = "cpu"
```

**Issue**: Model download fails
```bash
# Manual download
python -c "from ultralytics import YOLO; YOLO('yolov8m.pt').predict('test.jpg')"
```

**Issue**: Camera source fails
```bash
# Verify video file exists
# Or use camera index: 0, 1, 2 for webcams
```

## License

This project is provided as-is for crowd management and safety applications.

## Support

For issues or questions, ensure all dependencies are installed and GPU drivers are updated.
