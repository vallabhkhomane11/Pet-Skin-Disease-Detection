import os
from train_dog import get_dog_dataset
from train_cat import get_cat_dataset
from data_preprocessing import load_data
from model_building import build_model
from tensorflow.keras.callbacks import EarlyStopping
import matplotlib.pyplot as plt

def train_model_if_not_exists(model_path, train_dir, valid_dir, test_dir, class_names):
    """
    Train a model if it doesn't already exist.
    
    Args:
        model_path: Path where the model should be saved
        train_dir: Path to training data
        valid_dir: Path to validation data
        test_dir: Path to test data
        class_names: List of class names
    """
    if os.path.exists(model_path):
        print(f"Model already exists at {model_path}. Skipping training.")
        return
    
    print(f"Training model: {model_path}")
    
    # Load data
    train_data, valid_data, test_data, _ = load_data(train_dir, valid_dir, test_dir)

    # Build model
    model = build_model(len(class_names))
    model.summary()

    # Train model
    early_stopping = EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True)
    history = model.fit(train_data, validation_data=valid_data, epochs=20, callbacks=[early_stopping])

    # Plot curves
    plt.figure(figsize=(12,5))
    plt.subplot(1,2,1)
    plt.plot(history.history['accuracy'], label="Train Accuracy")
    plt.plot(history.history['val_accuracy'], label="Validation Accuracy")
    plt.legend()
    plt.title("Accuracy Curve")

    plt.subplot(1,2,2)
    plt.plot(history.history['loss'], label="Train Loss")
    plt.plot(history.history['val_loss'], label="Validation Loss")
    plt.legend()
    plt.title("Loss Curve")

    # Save after training
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    model.save(model_path)
    print(f"Model saved as {model_path}")

def train_all_models():
    """
    Train both dog and cat skin disease detection models if they don't exist.
    """
    print("Checking and training models if needed...")
    
    # Dog model
    dog_model_path = "../models/dog_skin_disease_model.h5"
    dog_train_dir, dog_valid_dir, dog_test_dir = get_dog_dataset()
    # Get dog class names
    dog_class_names = ["Dermatitis", "Fungal Infections", "Healthy", "Hypersensitivity", "Demodicosis", "Ringworm"]
    train_model_if_not_exists(dog_model_path, dog_train_dir, dog_valid_dir, dog_test_dir, dog_class_names)
    
    # Cat model
    cat_model_path = "../models/cat_skin_disease_model.h5"
    cat_train_dir, cat_valid_dir, cat_test_dir = get_cat_dataset()
    # Get cat class names
    cat_class_names = ["Flea Allergy", "Health", "Ringworm", "Scabies"]
    train_model_if_not_exists(cat_model_path, cat_train_dir, cat_valid_dir, cat_test_dir, cat_class_names)
    
    print("All models checked and trained if needed!")

if __name__ == "__main__":
    train_all_models()