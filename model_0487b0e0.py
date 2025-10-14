import tensorflow as tf
from tensorflow import keras

# Create a simple Sequential model
model = keras.Sequential([
    keras.layers.Dense(1, input_shape=(1,))
])

# Print the model summary
model.summary()