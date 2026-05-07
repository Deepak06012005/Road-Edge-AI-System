from flask import Flask, render_template, Response, send_file, jsonify
import cv2
import os
from perception_agent import PerceptionAgent
from analysis_agent import AnalysisAgent
from infrastructure_agent import InfrastructureAgent
from communication_agent import CommunicationAgent

app = Flask(__name__)

# --- INITIALIZE ALL AGENTS ---
eyes = PerceptionAgent()
brain = AnalysisAgent()
reporter = InfrastructureAgent()
comm_agent = CommunicationAgent()

# Global state
is_running = False
current_alert = {"status": "SAFE", "color": "green", "distance": 0}

def generate_frames():
    global is_running, current_alert
    
    if not eyes.cap.isOpened():
        eyes.cap.open(0)

    while is_running:
        frame = eyes.get_clean_frame()
        if frame is None:
            continue
        
        # 1. AI ANALYSIS
        results = brain.analyze_frame(frame)
        detections = results.pandas().xyxy[0]
        
        # Reset alert status for the current frame
        temp_alert = {"status": "SAFE", "color": "green", "distance": 999}

        if not detections.empty:
            for _, row in detections.iterrows():
                label = row['name']
                
                # MODULE A: ROAD DAMAGE DETECTION (Front Camera Logic)
                if label in ['pothole', 'crack']:
                    reporter.report_damage(label)
                
                # MODULE B: EARLY DETECTION ALERT (Rear/Surrounding Logic)
                if label in ['car', 'truck', 'bus']:
                    width = row['xmax'] - row['xmin']
                    dist = comm_agent.calculate_distance(width)
                    status = comm_agent.get_alert_status(dist)
                    
                    # Keep the most critical alert found in the frame
                    if dist < temp_alert['distance']:
                        color = "red" if dist <= 50 else "orange" if dist <= 100 else "green"
                        temp_alert = {"status": status, "color": color, "distance": round(dist, 1)}

        current_alert = temp_alert

        # 2. PREPARE WEB STREAM
        annotated_frame = results.render()[0]
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        if not ret:
            continue
            
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start')
def start():
    global is_running
    is_running = True
    return "Started"

@app.route('/stop')
def stop():
    global is_running
    is_running = False
    return "Stopped"

@app.route('/get_alerts')
def get_alerts():
    """Endpoint for the website to fetch the latest V2V alerts"""
    return jsonify(current_alert)

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/download_log')
def download_log():
    log_path = 'road_damage_log.csv'
    if os.path.exists(log_path):
        return send_file(log_path, as_attachment=True)
    return "No logs found."

if __name__ == "__main__":
    app.run(debug=True, port=5000, threaded=True)
