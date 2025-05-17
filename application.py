import tkinter as tk
from tkinter import filedialog, Label, Button

import numpy as np
import tensorflow as tf
from PIL import Image, ImageTk

# Load the trained model
model = tf.keras.models.load_model('wheat_plant_disease_model.keras')  # update path if needed

# Class names
classes = ["Crown and Root Rot", "Healthy Wheat", "Leaf Rust", "Wheat Loose Smut"]


# Preprocess image
def load_and_preprocess_image(path, img_size=(128, 128)):
    img = tf.keras.preprocessing.image.load_img(path, target_size=img_size)
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array


# Predict and display result
def predict_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")])
    if not file_path:
        return

    # Show image
    img = Image.open(file_path)
    img.thumbnail((250, 250))
    img = ImageTk.PhotoImage(img)
    image_label.config(image=img)
    image_label.image = img

    # Predict
    input_image = load_and_preprocess_image(file_path)
    prediction = model.predict(input_image)[0]
    predicted_index = np.argmax(prediction)
    predicted_class = classes[predicted_index]
    result_label.config(text=f"Predicted: {predicted_class}\nProbability: {prediction[predicted_index] * 100:.2f} %")


# Setup GUI
root = tk.Tk()
root.title("Wheat Plant Disease Classifier")

select_button = Button(root, text="Select Image", command=predict_image)
select_button.pack(pady=10)

image_label = Label(root)
image_label.pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
