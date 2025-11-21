import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image as PILImage

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load the trained model
model = load_model('skin_cancer_detection_model.h5')

# Class names (update these based on your model)
CLASS_NAMES = ['Melanoma', 'Melanocytic nevus', 'Basal cell carcinoma', 'Actinic keratosis', 
               'Benign keratosis', 'Dermatofibroma', 'Vascular lesion', 'Squamous cell carcinoma']

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def is_image_blank(img_path):
    """Check if an image is blank or mostly uniform"""
    try:
        # Read image using PIL
        img = PILImage.open(img_path)
        if img is None:
            return True
        
        # Convert to grayscale if needed
        if img.mode != 'L':
            img = img.convert('L')
        
        # Convert to numpy array
        img_array = np.array(img)
        
        # Calculate statistics
        mean_value = np.mean(img_array)
        std_dev = np.std(img_array)
        min_value = np.min(img_array)
        max_value = np.max(img_array)
        value_range = max_value - min_value
        
        # Check if image is completely uniform (all pixels are the same)
        if min_value == max_value:
            return True
        
        # Check if image is mostly black (mean < 30 and low variation)
        if mean_value < 30 and std_dev < 15:
            return True
        
        # Check if image is mostly white (mean > 225 and low variation)
        if mean_value > 225 and std_dev < 15:
            return True
        
        # Check if image has very low variation (very uniform)
        if std_dev < 10:
            return True
        
        # Check if the range of pixel values is very small (less than 20 out of 255)
        if value_range < 20:
            return True
        
        # Check if image has very few unique values (suggests it's mostly uniform)
        unique_values = len(np.unique(img_array))
        if unique_values < 50:  # Very few unique colors suggests a blank/uniform image
            return True
        
        # Check if most pixels are within a small range (e.g., 90% of pixels within 10 values)
        # This catches images that are mostly one color with slight variations
        pixel_range = max_value - min_value
        if pixel_range < 30:
            # Count pixels within the middle 50% of the range
            mid_low = min_value + (pixel_range * 0.25)
            mid_high = min_value + (pixel_range * 0.75)
            pixels_in_mid_range = np.sum((img_array >= mid_low) & (img_array <= mid_high))
            if pixels_in_mid_range > (img_array.size * 0.9):  # 90% of pixels in middle range
                return True
        
        return False
    except Exception as e:
        print(f"Error checking if image is blank: {e}")
        return False  # Don't assume blank if we can't check - let it process

def predict_skin_cancer(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0
    
    predictions = model.predict(img_array, verbose=0)
    predicted_class = np.argmax(predictions[0])
    # Convert to native Python float for JSON serialization
    confidence = float(round(100 * float(np.max(predictions[0])), 2))
    
    return CLASS_NAMES[predicted_class], confidence

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/prevention')
def prevention():
    return render_template('prevention.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/stories')
def stories():
    return render_template('stories.html')

@app.route('/webcam')
def webcam():
    return render_template('webcam.html')

@app.route('/find_dermatologist')
def find_dermatologist():
    return render_template('find_dermatologist.html')

@app.route('/book_appointment')
def book_appointment():
    doctor = request.args.get('doctor', '')
    return render_template('book_appointment.html', doctor=doctor)

@app.route('/process_webcam', methods=['POST'])
def process_webcam():
    """Process image captured from webcam"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save the file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Check if image is blank
        if is_image_blank(filepath):
            # Clean up the file
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'error': 'The captured image appears to be blank. Please ensure the webcam is showing a clear image before capturing.'}), 400
        
        # Process the image
        try:
            result, confidence = predict_skin_cancer(filepath)
            
            # Clean up the file after processing
            if os.path.exists(filepath):
                os.remove(filepath)
            
            return jsonify({
                'result': result,
                'confidence': float(confidence),  # Ensure it's a native Python float
                'result_url': url_for('find_dermatologist')
            })
        except Exception as e:
            # Clean up the file on error
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'error': f'Error processing image: {str(e)}'}), 500
            
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['file']
        
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Check if image is blank
            if is_image_blank(filepath):
                flash('The uploaded image appears to be blank. Please upload a valid image.')
                if os.path.exists(filepath):
                    os.remove(filepath)
                return redirect(request.url)
            
            try:
                result, confidence = predict_skin_cancer(filepath)
                return render_template('result.html', 
                                      result=result, 
                                      confidence=confidence,
                                      filename=filename)
            except Exception as e:
                flash(f'Error processing image: {str(e)}')
                return redirect(request.url)
    
    return render_template('upload.html')

if __name__ == '__main__':
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)