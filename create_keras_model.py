import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Create a simple Sequential model
model = keras.Sequential([
    layers.Dense(10, activation='relu', input_shape=(784,)),  # Example: 784 input units, 10 output units with ReLU activation
])

# Print the model summary to verify its structure
model.summary()

# Compile the model (optional for just saving the structure)
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy')

# Save the model's architecture config to a Python file.
# Note: This saves the config, not the weights. Saving weights requires a different method.
config = model.get_config()
model_class = model.__class__.__name__

# Generate a random filename
import random
import string
random_filename = 'keras_model_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.py'

# Write the model definition to the file
with open(random_filename, 'w') as f:
    f.write(f'''
# Generated Keras Model Configuration
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Model class name: {model_class}
config = {config}

# Recreate the model from the config
model = keras.Sequential.from_config(config)

# Optional: Compile the model
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy')

print("Model loaded from config.")
print(model.summary())
''')

print(f"Keras model config saved to {random_filename}")
