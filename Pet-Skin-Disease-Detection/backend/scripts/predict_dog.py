import tensorflow as tf
import numpy as np
import cv2
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing import image
from disease_recommendations import get_recommendations

def predict_image(img_path, model_path="../models/dog_skin_disease_model.h5"):
    model = tf.keras.models.load_model(model_path)

    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    predictions = model.predict(img_array)
    predicted_class = np.argmax(predictions)

    class_labels = ["Dermatitis", "Fungal Infections", "Healthy", "Hypersensitivity", "Demodicosis", "Ringworm"]
    predicted_label = class_labels[predicted_class]

    plt.imshow(cv2.imread(img_path)[:, :, ::-1])
    plt.axis("off")
    plt.title(f"Predicted: {predicted_label}")
    plt.show()

    # Get AI recommendations for the condition
    recommendations = get_recommendations('dog', predicted_label)
    
    result = {
        'diagnosis': predicted_label,
        'recommendations': recommendations
    }
    
    return result

if __name__ == "__main__":
    test_image = "../uploads/27_png.rf.ca939d8942f39c45681c64905bebe538.jpg"
    result = predict_image(test_image)
    
    print(f"\nDiagnosis: {result['diagnosis']}")
    print("\nRecommendations:")
    for category, items in result['recommendations'].items():
        print(f"\n{category.upper()}:")
        if isinstance(items, list):
            for item in items:
                print(f"- {item}")
        else:
            print(f"- {items}")
