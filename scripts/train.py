import matplotlib.pyplot as plt
from tensorflow.keras.callbacks import EarlyStopping
from dataset_setup import get_dataset
from data_preprocessing import load_data
from model_building import build_model

# Get dataset paths
train_dir, valid_dir, test_dir = get_dataset()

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
model.save("../model/dog_skin_disease_model.h5")
print("Model saved as ../model/dog_skin_disease_model.h5")
