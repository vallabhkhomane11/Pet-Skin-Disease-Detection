import tensorflow as tf
import numpy as np
import cv2
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing import image

def predict_image(img_path, model_path="../model/dog_skin_disease_model.h5"):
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

    return predicted_label

if __name__ == "__main__":
    test_image = "../uploads/test2_healthy.jpg"  # 🔁 change this path
    predict_image(test_image)
