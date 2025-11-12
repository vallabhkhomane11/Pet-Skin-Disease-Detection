import os

def get_dog_dataset():
    # Use relative paths for dataset
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    base_path = os.path.join(base_dir, "datasets", "dogs")
    
    train_dir = os.path.join(base_path, "train")
    valid_dir = os.path.join(base_path, "valid")
    test_dir = os.path.join(base_path, "test")

    print("Dataset is ready!")
    print(f"Train Data Path: {train_dir}")
    print(f"Validation Data Path: {valid_dir}")
    print(f"Test Data Path: {test_dir}")

    return train_dir, valid_dir, test_dir

if __name__ == "__main__":
    get_dog_dataset()
