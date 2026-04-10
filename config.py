class FruinLoS:
    NORMAL_MAX   = 0.43   
    WARNING_MAX  = 1.08   

    LABELS = {
        "NORMAL":   "LoS A/B — Free flow",
        "WARNING":  "LoS C/D — Restricted",
        "CRITICAL": "LoS E/F — Danger/Extreme",
    }

    @staticmethod
    def classify(density: float) -> str:
        if density >= FruinLoS.WARNING_MAX: return "CRITICAL"
        if density >= FruinLoS.NORMAL_MAX:  return "WARNING"
        return "NORMAL"


class GlobalConfig:
    MODEL_PATH     = "yolov8m.pt"
    CONF_THRESHOLD = 0.25
    IOU_THRESHOLD  = 0.45
    DEVICE         = "cuda"
    HALF_PRECISION = False  
    ESP32_URL      = "http://172.20.10.11:8080/video"


CAMERA_PROFILES = {
    i: {
        "name": f"Zone {i+1}",
        "area_m2": 35.0,
        "camera_coverage": 0.85,
        "real_dims": [4.5, 8.0], 
        "ground_points": [[420, 191], [565, 186], [844, 474], [228, 474]],
        "use_csrnet": True if i == 2 else False,
    } for i in range(4)
}

def get_profile(camera_id: int) -> dict:
    return CAMERA_PROFILES.get(camera_id, CAMERA_PROFILES[0])

def effective_area(profile: dict) -> float:
    return profile.get("area_m2", 1.0) * profile.get("camera_coverage", 1.0)
