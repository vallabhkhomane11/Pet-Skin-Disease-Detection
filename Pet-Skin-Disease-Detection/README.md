# Pet Skin Disease Detection

## Overview
This project detects skin diseases in pets (dogs and cats) using computer vision and deep learning techniques. By analyzing images, the model can classify various skin conditions, helping in early detection and intervention for animal welfare.

## Features
- **Multi-Species Support:** Detects skin diseases in both dogs and cats
- **Automated Disease Detection:** Identifies various skin conditions from pet images
- **Deep Learning Models:** Uses CNN-based architectures for classification
- **Web Interface:** User-friendly web application for easy interaction
- **Preprocessing Pipeline:** Includes image augmentation and normalization
- **Evaluation Metrics:** Uses accuracy, precision, recall, and F1-score for performance assessment

## Supported Conditions

### Dogs (6 conditions)
- Dermatitis
- Fungal Infections
- Healthy (no disease)
- Hypersensitivity
- Demodicosis
- Ringworm

### Cats (4 conditions)
- Flea Allergy
- Healthy (no disease)
- Ringworm
- Scabies

## Technologies Used
- Python 3.8+
- TensorFlow/Keras
- Flask (Web Framework)
- OpenCV
- NumPy & Pandas
- Matplotlib & Seaborn
- Scikit-learn

## Project Structure
```
Pet-Skin-Disease-Detection/
├── backend/
│   ├── api/              # Flask web application
│   ├── datasets/         # Training datasets (dogs and cats)
│   ├── models/           # Pre-trained models
│   └── scripts/          # Training and evaluation scripts
├── frontend/
│   ├── static/           # CSS, JavaScript files
│   └── templates/        # HTML templates
├── uploads/              # User uploaded images
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Clone the Repository
```bash
git clone <repository-url>
cd Pet-Skin-Disease-Detection
```

### Create a Virtual Environment (Recommended)
```bash
python -m venv pet_disease_env
# On Windows
pet_disease_env\Scripts\activate
# On macOS/Linux
source pet_disease_env/bin/activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

If you encounter NumPy installation issues, try:
```bash
pip install --only-binary=all numpy
pip install -r requirements.txt
```

## Usage

### Running the Web Application
1. Make sure you're in the project directory
2. Activate your virtual environment (if created)
3. Run the Flask application:
```bash
python backend/api/app.py
```
4. Open your web browser and go to `http://localhost:5000`

### Using the Web Interface
1. Select whether you're uploading an image of a dog or cat
2. Choose an image file from your device
3. Click "Predict" to analyze the image
4. View the predicted skin condition

### Training Models (Optional)
If you want to retrain the models:

For dogs:
```bash
python backend/scripts/train_dog.py
```

For cats:
```bash
python backend/scripts/train_cat.py
```

To train both models:
```bash
python backend/scripts/train_all_models.py
```

### Evaluating Models
To evaluate model performance:

For dogs:
```bash
python backend/scripts/evaluate_dog.py
```

For cats:
```bash
python backend/scripts/evaluate_cat.py
```

## Model Performance

### Dog Skin Disease Detection Model
- **Overall Accuracy:** 83%
- **Class-wise Performance:**
  - Dermatitis: 75% F1-score
  - Fungal Infections: 65% F1-score
  - Healthy: 84% F1-score
  - Hypersensitivity: 67% F1-score
  - Demodicosis: 92% F1-score
  - Ringworm: 89% F1-score

### Cat Skin Disease Detection Model
- **Overall Accuracy:** 90%
- **Class-wise Performance:**
  - Flea Allergy: 91% F1-score
  - Healthy: 85% F1-score
  - Ringworm: 90% F1-score
  - Scabies: 94% F1-score

## Dataset Information

### Dog Dataset
- Source: Kaggle Dogs Skin Diseases Image Dataset
- Classes: 6 (Dermatitis, Fungal Infections, Healthy, Hypersensitivity, Demodicosis, Ringworm)
- Total Images: ~4,300
- Split: Train (70%), Validation (20%), Test (10%)

### Cat Dataset
- Custom curated dataset
- Classes: 4 (Flea Allergy, Healthy, Ringworm, Scabies)
- Total Images: ~1,000
- Split: Train (70%), Validation (20%), Test (10%)

## Troubleshooting

### Common Issues

1. **Module not found errors:**
   - Ensure all dependencies are installed with `pip install -r requirements.txt`
   - Check that you're in the correct directory

2. **Model loading errors:**
   - Verify that model files exist in `backend/models/`
   - If missing, train the models using the training scripts

3. **Port already in use:**
   - Change the port in `backend/api/app.py` or stop other applications using port 5000

4. **Permission errors:**
   - Ensure you have write permissions in the project directory

### NumPy Installation Issues
If you encounter issues with NumPy during installation:
```bash
pip install --only-binary=all numpy
pip install -r requirements.txt
```

## Acknowledgments
- Kaggle for the dog skin disease dataset
- TensorFlow and Keras for the deep learning framework
- Flask for the web framework
- OpenCV for image processing capabilities