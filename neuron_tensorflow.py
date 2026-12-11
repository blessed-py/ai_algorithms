# Simulating a single artificial neuron using TensorFlow
# The neuron learns the AND gate: output = sigmoid(w1*x1 + w2*x2 + b)
import numpy as np
import tensorflow as tf

# Training data for the AND gate
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=np.float32)
y = np.array([[0], [0], [0], [1]], dtype=np.float32)

# One neuron: 2 inputs -> 1 output with sigmoid activation
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(2,)),
    tf.keras.layers.Dense(1, activation='sigmoid'),
])

model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=0.1),
              loss='binary_crossentropy',
              metrics=['accuracy'])

model.fit(X, y, epochs=500, verbose=0)

weights, bias = model.layers[0].get_weights()
print("Weights:", weights.flatten())
print("Bias:", bias)

print("\nInput -> Output")
predictions = model.predict(X, verbose=0)
for inputs, p in zip(X, predictions):
    print(inputs.astype(int), "->", round(float(p[0]), 3), "=>", int(p[0] > 0.5))
