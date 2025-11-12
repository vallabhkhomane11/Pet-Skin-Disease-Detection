import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from tensorflow.keras.models import load_model
from sklearn.metrics import classification_report, confusion_matrix
from dataset_setup_dog import get_dog_dataset
from data_preprocessing import load_data

# Load dataset
train_dir, valid_dir, test_dir = get_dog_dataset()
_, _, test_data, class_names = load_data(train_dir, valid_dir, test_dir)

# Set up model path
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(base_dir, "models", "dog_skin_disease_model.h5")

# Check if model exists
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found at {model_path}. Please train the model first.")

# Load model
print(f"Loading model from: {model_path}")
model = load_model(model_path)

# Predictions
y_pred = model.predict(test_data)
y_pred_classes = np.argmax(y_pred, axis=1)
y_true = test_data.classes

# Report
print(classification_report(y_true, y_pred_classes, target_names=class_names))

# Confusion Matrix
conf_matrix = confusion_matrix(y_true, y_pred_classes)
plt.figure(figsize=(8,6))
sns.heatmap(conf_matrix, annot=True, fmt="d", cmap="Blues", xticklabels=class_names, yticklabels=class_names)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
plt.show()
