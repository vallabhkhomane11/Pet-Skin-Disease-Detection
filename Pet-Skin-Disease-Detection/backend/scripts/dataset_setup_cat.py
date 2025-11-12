import os

def get_cat_dataset():
    """
    Get paths to the cat skin disease dataset.
    """
    # Define dataset paths for cats using relative paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    train_dir = os.path.join(base_dir, "datasets", "cats", "train")
    valid_dir = os.path.join(base_dir, "datasets", "cats", "valid")
    test_dir = os.path.join(base_dir, "datasets", "cats", "test")

    print("Cat dataset is ready!")
    print(f"Train Data Path: {train_dir}")
    print(f"Validation Data Path: {valid_dir}")
    print(f"Test Data Path: {test_dir}")

    return train_dir, valid_dir, test_dir

if __name__ == "__main__":
    get_cat_dataset()