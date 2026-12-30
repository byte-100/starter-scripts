import numpy as np
import tensorflow as tf

x_sample = np.array([[0.2, 0.8], [0.9, 0.1]], dtype=np.float32)
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(2,)),
    tf.keras.layers.Dense(8, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])

probs = model(x_sample)
print("Predicted probabilities:\n", probs.numpy())