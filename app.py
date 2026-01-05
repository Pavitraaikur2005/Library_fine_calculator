from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='.')
CORS(app)

RATE_PER_DAY = 10

@app.route('/')
def index():
    return send_from_directory('.', 'index1.html')

@app.route('/api/calculate', methods=['POST'])
def calculate():
    # debug: show raw request body for troubleshooting
    raw = request.get_data(as_text=True)
    app.logger.debug('DEBUG /api/calculate raw body: %s', raw)

    data = request.get_json(silent=True) or {}
    # accept multiple key names from the frontend
    name = (data.get('name') or data.get('studentName') or '').strip()
    usn = (data.get('usn') or data.get('USN') or '').strip()

    # robust numeric parsing for days
    days = 0
    if 'days' in data:
        try:
            # allow strings or floats - convert to int days
            days = int(float(str(data.get('days')).strip()))
        except (TypeError, ValueError):
            days = 0

    # allow client to supply a custom per-day rate; fall back to server default
    try:
        rate = float(str(data.get('rate', RATE_PER_DAY)).strip())
    except (TypeError, ValueError):
        rate = RATE_PER_DAY

    fine = round(days * rate, 2)

    resp = {
        'name': name,
        'usn': usn,
        'days': days,
        'fine': fine,
        'rate': rate
    }
    return jsonify(resp)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
