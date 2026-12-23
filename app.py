from flask import Flask, request, jsonify, render_template
from model import GEMINI_3_5_FLASH_LITE_response, GEMINI_4_CARBON_response, GEMINI_4_NEON_response
import time

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    user_message = data.get('message')
    model = data.get('model')
    
    if not user_message or not model:
        return jsonify({"error": "Missing message or model selection"}), 400
    
    system_prompt = "You are an AI Software Architect . Provide a helpful and concise response."
    
    start_time = time.time()
    
    try:
        if model == 'GEMINI_3_5_FLASH_LITE':
            result = GEMINI_3_5_FLASH_LITE_response(system_prompt, user_message)
        elif model == 'GEMINI_4_CARBON':
            result = GEMINI_4_CARBON_response(system_prompt, user_message)
        elif model == 'GEMINI_4_NEON':
            result = GEMINI_4_NEON_response(system_prompt, user_message)
        else:
            return jsonify({"error": "Invalid model selection"}), 400
        
        result['duration'] = time.time() - start_time
        return jsonify(result)
    except Exception as e:
        return jsonify({"error 1": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
