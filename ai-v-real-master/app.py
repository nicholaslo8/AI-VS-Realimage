from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from werkzeug.utils import secure_filename
import numpy as np
import os

# Initialize Flask
app = Flask(__name__, template_folder='templates')

# Define paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model', 'ai_imageclassifier.h5')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')

# Load the AI model
try:
    model = load_model(MODEL_PATH)
except Exception as e:
    print("Error loading model:", e)

# Folder to store uploaded images
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Main route for image upload
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('index.html', result="No file part", filepath=None)
        file = request.files['file']
        if file.filename == '':
            return render_template('index.html', result="No selected file", filepath=None)

        if file:
            # Secure the filename and save the file to the uploads folder
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # Preprocess the image and make a prediction
            try:
                img = load_img(filepath, target_size=(32, 32))  # Adjust to the model's input size
                img_array = img_to_array(img) / 255.0
                img_array = np.expand_dims(img_array, axis=0)
                prediction = model.predict(img_array)[0][0]
                result = "Real" if prediction > 0.5 else "AI-Generated"

                # Send the relative path to the template
                return render_template('index.html', result=result, filepath=f'uploads/{filename}')
            except Exception as e:
                print("Error during prediction:", e)
                return render_template('index.html', result="Prediction error", filepath=None)

    return render_template('index.html', result=None, filepath=None)


# Run the Flask server
if __name__ == '__main__':
    app.run(debug=True)
