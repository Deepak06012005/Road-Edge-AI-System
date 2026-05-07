class CommunicationAgent:
    def __init__(self):
        # Thresholds in meters
        self.WARNING_ZONE = 100
        self.DANGER_ZONE = 50

    def calculate_distance(self, box_width):
        """
        Simulates distance estimation based on object width in pixels.
        In a real system, you'd use focal length or stereo vision.
        """
        # Example: A standard car width in pixels at 50m might be 150px
        # This is a simplified inverse relationship for your prototype
        if box_width == 0: return 999
        estimated_dist = (150 * 50) / box_width 
        return estimated_dist

    def get_alert_status(self, distance):
        if distance <= self.DANGER_ZONE:
            return "CRITICAL: SLOW DOWN (50M)"
        elif distance <= self.WARNING_ZONE:
            return "WARNING: VEHICLE AHEAD (100M)"
        return "SAFE"