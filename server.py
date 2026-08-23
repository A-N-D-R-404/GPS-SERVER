from flask import Flask, request, jsonify, send_file
import time

app = Flask(__name__)

# Храним последние координаты
last_data = {
    'lat': None,
    'lon': None,
    'battery': None,
    'device': 'Phone',
    'timestamp': None
}

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/latest')
def latest():
    return jsonify(last_data)

@app.route('/tracker', methods=['GET', 'POST'])
def tracker():
    global last_data
    
    if request.method == 'GET':
        lat = request.args.get('lat')
        lon = request.args.get('lon')
        battery = request.args.get('battery')
        device = request.args.get('device', 'Phone')
    else:
        data = request.get_json()
        lat = data.get('lat') if data else None
        lon = data.get('lon') if data else None
        battery = data.get('battery') if data else None
        device = data.get('device', 'Phone') if data else 'Phone'
    
    if lat and lon:
        last_data['lat'] = lat
        last_data['lon'] = lon
        last_data['battery'] = battery
        last_data['device'] = device
        last_data['timestamp'] = time.strftime('%H:%M:%S')
        
        print(f"[{last_data['timestamp']}] {device}: {lat}, {lon} | Батарея: {battery}%")
        return "OK", 200
    
    return "No data", 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)