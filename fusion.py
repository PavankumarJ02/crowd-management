class FusionEngine:
    """
    Fusion logic for combining risk assessments, trends, and crowd counts.
    """
    
    def fuse(self, camera_risk, camera_trend, camera_count):
        """
        Fuse multiple signals to make a unified decision.
        
        Args:
            camera_risk: Risk level (NORMAL, WARNING, CRITICAL)
            camera_trend: Trend direction (INCREASING, STABLE, DECREASING)
            camera_count: Current crowd count
            
        Returns:
            Tuple of (overall_status, recommendation)
        """
        if camera_risk == "CRITICAL":
            return "CRITICAL", "Immediate action required"

        if camera_risk == "WARNING":
            if camera_trend == "INCREASING":
                return "WARNING", "Monitor closely"

        return "NORMAL", "No action required"
