# 🌾 Wheat Plant Disease Classification

This project uses a Convolutional Neural Network (CNN) built with TensorFlow and Keras to classify wheat plant images
into one of the following categories:

- Crown and Root Rot
- Healthy Wheat
- Leaf Rust
- Wheat Loose Smut

The model was trained on custom image datasets and achieves good classification accuracy on validation and test sets.

---

All images are resized to **128x128 RGB** during preprocessing.

---

## 🧠 Model Architecture

The CNN model includes:

- 4 convolutional blocks with filters: 32, 64, 128, and 256
- Batch normalization and max-pooling after each block
- A dense layer of 512 units with ReLU activation and dropout
- Output layer with softmax activation for 4 categories

---

## 📊 Training Results

- Model trained for **30 epochs**
- Achieved high training and validation accuracy

### 📈 Accuracy vs Epochs

![Accuracy Plot](Doc/accuracy_plot.png)

### 📉 Confusion Matrix

![Confusion Matrix](Doc/confusion_matrix.png)

---

## 🧪 How to Use

Install with:

```bash
pip install tensorflow numpy matplotlib seaborn scikit-learn
```

Run with

```bash
python application.py
```

---

## 🔍 References

[TensorFlow Documentation](https://www.tensorflow.org/)

[Image Dataset From Directory](https://www.tensorflow.org/api_docs/python/tf/keras/preprocessing/image_dataset_from_directory)

[CNN](https://stanford.edu/~shervine/teaching/cs-230/cheatsheet-convolutional-neural-networks)

[Classification Report](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html)

[Confusion Matrix](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html)