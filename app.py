from flask import Flask, jsonify, request
import logging
from datetime import datetime

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/')
def home():
    logger.info("Homepage visited")
    return jsonify({
        'message': 'LaunchDarkly Log Test',
        'endpoints': {
            '/': 'Home',
            '/test': 'Generate test log',
            '/spam': 'Generate 10 logs'
        }
    })

@app.route('/test')
def test():
    message = request.args.get('msg', 'Test log from LaunchDarkly test app')
    logger.info(f"TEST: {message}")
    return jsonify({
        'logged': message,
        'time': datetime.now().isoformat(),
        'note': 'Check LaunchDarkly Observe → Logs'
    })

@app.route('/spam')
def spam():
    for i in range(10):
        logger.info(f"Spam log #{i+1} - Testing LaunchDarkly log streaming")
    return jsonify({'generated': 10, 'note': 'Check LaunchDarkly Logs!'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
