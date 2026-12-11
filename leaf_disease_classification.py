# Detect Diseased vs Healthy Leaf using image classification with TensorFlow (CNN)
#
# Expected dataset folder layout (e.g. the PlantVillage dataset from Kaggle):
#   dataset/
#       healthy/    -> images of healthy leaves
#       diseased/   -> images of diseased leaves
#
# Usage: python leaf_disease_classification.py [path_to_dataset] [path_to_test_image]
import sys
import numpy as np
import tensorflow as tf

DATASET_DIR = sys.argv[1] if len(sys.argv) > 1 else "dataset"
IMG_SIZE = (128, 128)
BATCH_SIZE = 32

# Load images from folders; the folder name becomes the class label
train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR, validation_split=0.2, subset="training", seed=42,
    image_size=IMG_SIZE, batch_size=BATCH_SIZE)
val_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR, validation_split=0.2, subset="validation", seed=42,
    image_size=IMG_SIZE, batch_size=BATCH_SIZE)

class_names = train_ds.class_names
print("Classes:", class_names)

# Convolutional Neural Network
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=IMG_SIZE + (3,)),
    tf.keras.layers.Rescaling(1.0 / 255),
    tf.keras.layers.Conv2D(32, 3, activation='relu'),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Conv2D(64, 3, activation='relu'),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Conv2D(128, 3, activation='relu'),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dropout(0.5),
    tf.keras.layers.Dense(1, activation='sigmoid'),   # binary: healthy vs diseased
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.summary()

model.fit(train_ds, validation_data=val_ds, epochs=10)

loss, accuracy = model.evaluate(val_ds, verbose=0)
print(f"\nValidation accuracy: {accuracy * 100:.2f}%")

# Predict a single image, if one was given
if len(sys.argv) > 2:
    img = tf.keras.utils.load_img(sys.argv[2], target_size=IMG_SIZE)
    arr = np.expand_dims(tf.keras.utils.img_to_array(img), axis=0)
    p = float(model.predict(arr, verbose=0)[0][0])
    label = class_names[int(p > 0.5)]
    print(f"Prediction: {label} (score = {p:.3f})")
