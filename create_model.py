import keras
from keras import layers

# Create a simple Sequential model
model = keras.Sequential([
    layers.Dense(10, activation='relu', input_shape=(784,))  # Example: 10 neurons, ReLU activation
])

# Print the model summary
model.summary()

# Save the model architecture to a Python file
model.save('my_keras_model.h5')

# Note: Saving the architecture specifically to a .py file is unconventional.
# The above saves the full model. To save only the config (architecture) as JSON:
config_json = model.to_json()
with open('model_config.json', 'w') as json_file:
    json_file.write(config_json)

print("Model and config saved.")