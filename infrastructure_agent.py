import time
import csv

class InfrastructureAgent:
    def __init__(self):
        self.log_file = "road_damage_log.csv"
        # Create the log with headers if it doesn't exist
        with open(self.log_file, mode='a', newline='') as f:
            writer = csv.writer(f)
            # Log format: Timestamp, Type, Latitude, Longitude [cite: 110, 392]
            writer.writerow(["Timestamp", "Type", "Latitude", "Longitude"])

    def get_current_location(self):
        # Simulated GPS for your laptop (Digital Twin) [cite: 283, 371]
        # In Puducherry (the location of your institute) [cite: 22, 54]
        lat, lon = 11.9416, 79.8083 
        return lat, lon

    def report_damage(self, damage_type):
        lat, lon = self.get_current_location()
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        
        with open(self.log_file, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, damage_type, lat, lon])
        
        print(f"[ALERT] {damage_type} detected and geo-tagged at {lat}, {lon}") # [cite: 110, 244]