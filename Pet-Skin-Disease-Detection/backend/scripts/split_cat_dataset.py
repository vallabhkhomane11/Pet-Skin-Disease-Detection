import os
import shutil
import random
from pathlib import Path

def split_dataset(source_dir, train_dir, valid_dir, test_dir, split_ratios=(0.7, 0.2, 0.1)):
    """
    Split dataset into train, validation, and test sets.
    
    Args:
        source_dir: Path to the source dataset directory
        train_dir: Path to the train directory
        valid_dir: Path to the validation directory
        test_dir: Path to the test directory
        split_ratios: Tuple of (train_ratio, valid_ratio, test_ratio)
    """
    # Get all class directories
    class_dirs = [d for d in os.listdir(source_dir) if os.path.isdir(os.path.join(source_dir, d))]
    
    for class_name in class_dirs:
        class_source_path = os.path.join(source_dir, class_name)
        class_train_path = os.path.join(train_dir, class_name)
        class_valid_path = os.path.join(valid_dir, class_name)
        class_test_path = os.path.join(test_dir, class_name)
        
        # Create class directories if they don't exist
        os.makedirs(class_train_path, exist_ok=True)
        os.makedirs(class_valid_path, exist_ok=True)
        os.makedirs(class_test_path, exist_ok=True)
        
        # Get all image files in the class directory
        image_files = [f for f in os.listdir(class_source_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        # Shuffle the files
        random.shuffle(image_files)
        
        # Calculate split indices
        total_files = len(image_files)
        train_end = int(total_files * split_ratios[0])
        valid_end = train_end + int(total_files * split_ratios[1])
        
        # Split files
        train_files = image_files[:train_end]
        valid_files = image_files[train_end:valid_end]
        test_files = image_files[valid_end:]
        
        # Copy files to respective directories
        for file in train_files:
            shutil.copy2(os.path.join(class_source_path, file), os.path.join(class_train_path, file))
        
        for file in valid_files:
            shutil.copy2(os.path.join(class_source_path, file), os.path.join(class_valid_path, file))
        
        for file in test_files:
            shutil.copy2(os.path.join(class_source_path, file), os.path.join(class_test_path, file))
        
        print(f"Class {class_name}:")
        print(f"  Train: {len(train_files)} files")
        print(f"  Validation: {len(valid_files)} files")
        print(f"  Test: {len(test_files)} files")
        print()

if __name__ == "__main__":
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define paths
    source_dataset_path = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/CAT SKIN DISEASE"
    train_path = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/train"
    valid_path = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/valid"
    test_path = "d:/College/4th Year/Sem - 7/CV/Mini-Project/Pet-Skin-Disease-Detection/backend/datasets/cats/test"
    
    # Split the dataset
    split_dataset(source_dataset_path, train_path, valid_path, test_path)
    
    print("Dataset splitting completed!")