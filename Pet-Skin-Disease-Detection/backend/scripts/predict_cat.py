import tensorflow as tf
import numpy as np
import cv2
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing import image
from disease_recommendations import get_recommendations

def predict_cat_image(img_path, model_path="../models/cat_skin_disease_model.h5"):
    """
    Predict skin disease in a cat image.
    
    Args:
        img_path: Path to the image file
        model_path: Path to the trained model
    """
    model = tf.keras.models.load_model(model_path)

    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    predictions = model.predict(img_array)
    predicted_class = np.argmax(predictions)

    class_labels = ["Flea Allergy", "Health", "Ringworm", "Scabies"]
    predicted_label = class_labels[predicted_class]

    plt.imshow(cv2.imread(img_path)[:, :, ::-1])
    plt.axis("off")
    plt.title(f"Predicted: {predicted_label}")
    plt.show()

    # Get AI recommendations for the condition
    recommendations = get_recommendations('cat', predicted_label)
    
    result = {
        'diagnosis': predicted_label,
        'recommendations': recommendations
    }
    
    return result

if __name__ == "__main__":
    # Example usage with an available image
    test_image = "../uploads/aug3.jpg"
    result = predict_cat_image(test_image)
    
    print(f"\nDiagnosis: {result['diagnosis']}")
    print("\nRecommendations:")
    for category, items in result['recommendations'].items():
        print(f"\n{category.upper()}:")
        if isinstance(items, list):
            for item in items:
                print(f"- {item}")
        else:
            print(f"- {items}")