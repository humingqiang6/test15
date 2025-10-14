import tensorflow as tf
import numpy as np

# Load the model
model = tf.keras.models.load_model('simple_linear_model.h5')

# Example prediction (on an untrained model, this will be random)
x_new = np.array([6.0], dtype=float)
prediction = model.predict(x_new)
print(f"Prediction for input {x_new[0]}: {prediction[0][0]}")

