from tensorflow.keras.models import load_model

def save_model(model, filename="../models/dog_skin_disease_model.h5"):
    model.save(filename)
    print(f"Model saved as {filename}")

def load_saved_model(filename="../models/dog_skin_disease_model.h5"):
    model = load_model(filename)
    print(f"Model loaded from {filename}")
    return model
