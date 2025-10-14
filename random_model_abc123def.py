# This file defines a simple Keras model with one dense layer.
# It is saved with a random name as requested.
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Define the model
# Note: This example uses a Sequential model with one hidden dense layer and one output layer.
model = keras.Sequential([
    layers.Dense(64, activation='relu', input_shape=(10,)), # Input layer with 10 features, hidden layer with 64 neurons
    layers.Dense(1, activation='sigmoid') # Output layer with 1 neuron
])

# The model can be compiled like this:
# model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# The model can be saved like this:
# model.save('my_model.h5')