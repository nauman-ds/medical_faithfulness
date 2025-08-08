"""Flask web application for medical documentation faithfulness evaluator."""

from flask import Flask, render_template, request, jsonify
import os
import tempfile
import uuid
from werkzeug.utils import secure_filename
from utils import load_api_key, evaluate_faithfulness_flask
from config import SUPPORTED_FILE_TYPES

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Load API key at startup
api_key = load_api_key()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/evaluate', methods=['POST'])
def evaluate():
    try:
        if 'intended_file' not in request.files or 'predicted_file' not in request.files:
            return jsonify({'error': 'Both files are required'}), 400
        
        intended_file = request.files['intended_file']
        predicted_file = request.files['predicted_file']
        
        if intended_file.filename == '' or predicted_file.filename == '':
            return jsonify({'error': 'Please select both files'}), 400
        
        # Create unique temporary files
        temp_dir = tempfile.gettempdir()
        unique_id = str(uuid.uuid4())
        
        intended_path = os.path.join(temp_dir, f"intended_{unique_id}.txt")
        predicted_path = os.path.join(temp_dir, f"predicted_{unique_id}.txt")
        
        intended_file.save(intended_path)
        predicted_file.save(predicted_path)
        
        # Evaluate
        result = evaluate_faithfulness_flask(intended_path, predicted_path, api_key)
        
        # Cleanup
        os.remove(intended_path)
        os.remove(predicted_path)
        
        return jsonify({'result': result})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860, debug=True)