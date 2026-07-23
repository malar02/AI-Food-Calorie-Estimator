import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

# Load model
model = tf.keras.models.load_model("model/food_model.h5")

# Get class names automatically from train folder
train_path = "dataset/train"
class_names = sorted(os.listdir(train_path))

# Ask user for image path
img_path = input("Enter image path: ")

if not os.path.exists(img_path):
    print("Image file not found!")
    exit()

# Load image
img = image.load_img(img_path, target_size=(224, 224))
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)
img_array = img_array / 255.0

# Predict
prediction = model.predict(img_array)

index = np.argmax(prediction)
confidence = prediction[0][index] * 100

print("\nPrediction")
print("Food:", class_names[index])
print("Confidence:", round(confidence, 2), "%")