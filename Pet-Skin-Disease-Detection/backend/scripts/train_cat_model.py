import os
from train_cat import get_cat_dataset, load_data, build_model
from tensorflow.keras.callbacks import EarlyStopping
import matplotlib.pyplot as plt

def train_cat_skin_disease_model():
    """
    Train the cat skin disease detection model if it doesn't already exist.
    """
    model_path = "../models/cat_skin_disease_model.h5"
    
    # Check if model already exists
    if os.path.exists(model_path):
        print("Cat skin disease model already exists. Skipping training.")
        return
    
    print("Training cat skin disease detection model...")
    
    # Get dataset paths
    train_dir, valid_dir, test_dir = get_cat_dataset()

    # Load data
    train_data, valid_data, test_data, class_names = load_data(train_dir, valid_dir, test_dir)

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

if __name__ == "__main__":
    train_cat_skin_disease_model()