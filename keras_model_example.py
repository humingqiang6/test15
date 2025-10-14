import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Create a simple Sequential model
model = keras.Sequential([
    layers.Dense(10, activation='relu', input_shape=(8,)),  # Example: 8 input features, 10 neurons in the dense layer
    layers.Dense(1, activation='sigmoid')  # Example: Single output for binary classification
])

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

# Print model summary
model.summary()

# Save the model architecture and weights (optional)
model.save('random_model.h5')

# To save only the architecture to a Python file, you can serialize the config
config = model.to_json()
with open('model_config.json', 'w') as f:
    f.write(config)

# Save the weights to a separate file (optional)
model.save_weights('model_weights.h5')

print("Model created and saved!")