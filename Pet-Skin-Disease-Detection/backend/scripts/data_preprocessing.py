import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os

def load_data(train_dir, valid_dir, test_dir, img_size=(224, 224), batch_size=32):
    """
    Load and preprocess the dataset.
    
    Args:
        train_dir: Path to training data directory
        valid_dir: Path to validation data directory
        test_dir: Path to test data directory
        img_size: Target size for images
        batch_size: Batch size for training
        
    Returns:
        train_data, valid_data, test_data, class_names
    """
    datagen = ImageDataGenerator(rescale=1./255,
                                 rotation_range=20,
                                 zoom_range=0.2,
                                 horizontal_flip=True)

    train_data = datagen.flow_from_directory(train_dir, target_size=img_size, batch_size=batch_size, class_mode="categorical")
    valid_data = datagen.flow_from_directory(valid_dir, target_size=img_size, batch_size=batch_size, class_mode="categorical")
    test_data = datagen.flow_from_directory(test_dir, target_size=img_size, batch_size=batch_size, class_mode="categorical", shuffle=False)

    class_names = list(train_data.class_indices.keys())
    print("Class Labels:", class_names)

    return train_data, valid_data, test_data, class_names