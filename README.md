# Skin Cancer Detection Web Application

A Flask-based web application for skin cancer detection using AI/ML. This application allows users to upload images or capture images via webcam to detect potential skin cancer conditions.

## Features

- 🎥 **Webcam Integration**: Real-time image capture from webcam
- 📤 **Image Upload**: Upload images for analysis
- 🤖 **AI-Powered Detection**: Uses TensorFlow/Keras model for skin cancer detection
- 📊 **Confidence Scores**: Shows prediction confidence levels
- 👨‍⚕️ **Dermatologist Finder**: Find and book appointments with dermatologists
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Technologies Used

- **Backend**: Flask (Python)
- **Machine Learning**: TensorFlow, Keras
- **Frontend**: HTML, CSS, JavaScript
- **Image Processing**: PIL/Pillow, NumPy

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd major-project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - Windows (PowerShell):
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - Windows (CMD):
     ```cmd
     .venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install --upgrade pip
   pip install flask werkzeug numpy pillow tensorflow-cpu
   ```

5. **Add the model file**
   - The model file (`skin_cancer_detection_model.h5`) is not included in this repository due to GitHub's 100MB file size limit
   - You need to obtain the trained model file separately and place it in the project root directory
   - The model file should be approximately 111 MB
   - **Note**: Without the model file, the application will not work properly

## Running the Application

1. **Activate virtual environment** (if not already activated)

2. **Run the Flask application**
   ```bash
   python app.py
   ```

3. **Open in browser**
   - Navigate to `http://127.0.0.1:5000`

## Project Structure

```
major-project/
├── app.py                          # Main Flask application
├── skin_cancer_detection_model.h5  # Trained ML model
├── templates/                      # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── webcam.html
│   └── ...
├── static/                         # Static files
│   ├── css/
│   ├── js/
│   └── images/
├── uploads/                        # User uploaded images (not in git)
└── Skin_Data/                     # Training data (optional)
```

## Usage

1. **Webcam Detection**:
   - Click on "Try Now" or navigate to `/webcam`
   - Allow camera permissions
   - Position the skin area in front of the camera
   - Click "Capture Image"
   - View the analysis results

2. **Image Upload**:
   - Navigate to `/upload`
   - Select an image file
   - View the analysis results

## Model Information

The application uses a pre-trained Keras model for skin cancer detection. The model can classify images into the following categories:

- Melanoma
- Melanocytic nevus
- Basal cell carcinoma
- Actinic keratosis
- Benign keratosis
- Dermatofibroma
- Vascular lesion
- Squamous cell carcinoma

## Important Notes

- ⚠️ **This tool is for informational purposes only**
- ⚠️ **Not a substitute for professional medical advice**
- ⚠️ **Always consult a dermatologist for proper diagnosis**

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]

## Contact

[Add contact information here]

