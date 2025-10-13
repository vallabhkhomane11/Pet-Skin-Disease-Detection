import kagglehub
import os

def get_dataset():
    dataset_path = kagglehub.dataset_download("youssefmohmmed/dogs-skin-diseases-image-dataset")

    train_dir = os.path.join(dataset_path, "train")
    valid_dir = os.path.join(dataset_path, "valid")
    test_dir = os.path.join(dataset_path, "test")

    print("Dataset is ready!")
    print(f"Train Data Path: {train_dir}")
    print(f"Validation Data Path: {valid_dir}")
    print(f"Test Data Path: {test_dir}")

    return train_dir, valid_dir, test_dir

if __name__ == "__main__":
    get_dataset()
