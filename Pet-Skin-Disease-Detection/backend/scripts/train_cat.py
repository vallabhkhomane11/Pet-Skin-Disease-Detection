import matplotlib.pyplot as plt
from tensorflow.keras.callbacks import EarlyStopping
from data_preprocessing import load_data
from model_building import build_model
import os

def get_cat_dataset():
    """
    Get paths to the cat skin disease dataset.
    """
    # Define dataset paths
    train_dir = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/train"
    valid_dir = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/valid"
    test_dir = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/test"

    print("Cat dataset is ready!")
    print(f"Train Data Path: {train_dir}")
    print(f"Validation Data Path: {valid_dir}")
    print(f"Test Data Path: {test_dir}")

    return train_dir, valid_dir, test_dir

if __name__ == "__main__":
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

    plt.show()

    # Save after training
    model_save_path = "../models/cat_skin_disease_model.h5"
    os.makedirs(os.path.dirname(model_save_path), exist_ok=True)
    model.save(model_save_path)
    print(f"Model saved as {model_save_path}")