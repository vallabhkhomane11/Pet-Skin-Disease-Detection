from flask import Flask, render_template, request, jsonify
import os
import sys
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from werkzeug.utils import secure_filename

# Add scripts directory to Python path
scripts_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.append(scripts_dir)
from disease_recommendations import get_recommendations

# Configure template and static folders with absolute paths
# Use relative paths for portability
import os
base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
template_dir = os.path.join(base_dir, "frontend", "templates") 
static_dir = os.path.join(base_dir, "frontend", "static")

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

# Load the trained models
dog_model_path = "../models/dog_skin_disease_model.h5"
cat_model_path = "../models/cat_skin_disease_model.h5"

# Check if models exist
if not os.path.exists(dog_model_path):
    raise FileNotFoundError(f"Dog model not found at {dog_model_path}. Please train the dog model first.")

if not os.path.exists(cat_model_path):
    raise FileNotFoundError(f"Cat model not found at {cat_model_path}. Please train the cat model first.")

# Load models
dog_model = load_model(dog_model_path)
cat_model = load_model(cat_model_path)

# Define upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Class labels
DOG_CLASS_LABELS = ["Dermatitis", "Fungal Infections", "Healthy", "Hypersensitivity", "Demodicosis", "Ringworm"]
CAT_CLASS_LABELS = ["Flea Allergy", "Health", "Ringworm", "Scabies"]

@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        print("Received prediction request")
        if "file" not in request.files:
            print("No file in request")
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        print(f"Received file: {file.filename}")
        # Default to dog if pet_type is not provided
        pet_type = request.form.get("pet_type", "dog")
        print(f"Pet type: {pet_type}")
        
        if file.filename == "":
            print("No selected file")
            return jsonify({"error": "No selected file"}), 400

        filepath = os.path.join(app.config["UPLOAD_FOLDER"], secure_filename(file.filename))
        print(f"Saving file to: {filepath}")
        file.save(filepath)
        print("File saved successfully")

        # Preprocess image
        print("Loading and preprocessing image")
        img = image.load_img(filepath, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0
        print("Image preprocessed successfully")

        # Select model and class labels based on pet type
        if pet_type == "cat":
            model = cat_model
            class_labels = CAT_CLASS_LABELS
            print("Using cat model")
        else:
            model = dog_model
            class_labels = DOG_CLASS_LABELS
            print("Using dog model")

        # Predict
        print("Making prediction")
        predictions = model.predict(img_array)
        print(f"Predictions: {predictions}")
        class_index = np.argmax(predictions)
        result = class_labels[class_index]
        print(f"Prediction result: {result}")

        # Get recommendations for the condition
        recommendations = get_recommendations(pet_type, result)
        
        response = {
            "prediction": result,
            "pet_type": pet_type,
            "recommendations": recommendations
        }
        print(f"Sending response: {response}")
        return jsonify(response)
    except Exception as e:
        print(f"Error during prediction: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": f"Error during prediction: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)