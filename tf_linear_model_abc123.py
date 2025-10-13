import tensorflow as tf
import numpy as np

# Generate dummy data
X = np.random.rand(100, 1).astype(np.float32)
y = 3.5 * X + 2.0 + np.random.randn(100, 1).astype(np.float32) * 0.1

# Define the model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=(1,))
])

# Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Train the model
model.fit(X, y, epochs=100, verbose=0)

# Print final weights
print("Final weight:", model.layers[0].get_weights()[0][0][0])
print("Final bias:", model.layers[0].get_weights()[1][0])

# Save the model
model.save('/workspace/my_linear_model.h5')
print("Model saved successfully.")