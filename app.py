from flask import Flask, request, jsonify
from transformers import pipeline
import os

# --- MODEL LOADING ---
# This section loads your fine-tuned model from the saved directory.
# This happens only once when the application starts.
print("Loading model...")
try:
    # Path to the directory where your final model is saved
    model_path = "./final-xlm-roberta-emotion-detector"
    
    # Create a text-classification pipeline with your fine-tuned model.
    # We specify device=-1 to ensure it runs on the CPU, which is standard for
    # free-tier deployment services like Hugging Face Spaces.
    classifier = pipeline("text-classification", model=model_path, device=-1)
    
    print("✅ Model loaded successfully.")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    classifier = None

# --- FLASK APP DEFINITION ---
app = Flask(__name__)

@app.route('/')
def home():
    # A simple route to check if the API is running
    return "MindMate Text Emotion Detection API is running."

@app.route('/predict', methods=['POST'])
def predict():
    """
    The main prediction endpoint. It expects a JSON with a "text" key.
    """
    if not classifier:
        return jsonify({'error': 'Model is not loaded. Check server logs.'}), 500
        
    try:
        data = request.get_json()
        text_to_analyze = data.get('text', '')

        if not text_to_analyze:
            return jsonify({'error': 'No text provided in the request.'}), 400

        # Get the prediction from the pipeline. It returns a list with one dictionary.
        result = classifier(text_to_analyze)[0] 
        
        # Return the detected emotion and the model's confidence score
        return jsonify({
            'emotion': result['label'],
            'confidence': result['score']
        })

    except Exception as e:
        print(f"Error during prediction: {e}")
        return jsonify({'error': 'An error occurred during prediction.'}), 500

if __name__ == '__main__':
    # The port is automatically set by the deployment environment (Hugging Face)
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

