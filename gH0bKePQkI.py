import keras
from keras import layers

# Create a Sequential model
model = keras.Sequential()

# Add a Dense layer with 10 units and input shape of (784,)
model.add(layers.Dense(10, activation='relu', input_shape=(784,)))

# Save the model to a file
model.save('my_keras_model.h5')