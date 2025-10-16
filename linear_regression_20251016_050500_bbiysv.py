"""
Simple Linear Regression Model using TensorFlow
This script creates a basic linear regression model: y = wx + b
"""

import numpy as np
import tensorflow as tf

# Generate synthetic data for linear regression
# y = 3x + 2 + noise
np.random.seed(42)
X = np.random.randn(1000, 1).astype(np.float32)
y = 3 * X + 2 + 0.1 * np.random.randn(1000, 1).astype(np.float32)

# Define the model using Keras Sequential API
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,), name='linear_layer')
])

# Compile the model
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.01),
    loss='mean_squared_error',
    metrics=['mae']
)

print("Model Architecture:")
model.summary()

print("\nTraining the model...")
# Train the model
history = model.fit(X, y, epochs=100, verbose=0, validation_split=0.2)

print("Training completed!")
print(f"Final loss: {history.history['loss'][-1]:.4f}")

# Test the model with sample inputs
test_inputs = np.array([[0.0], [1.0], [2.0], [3.0]], dtype=np.float32)
predictions = model.predict(test_inputs)

print("\nSample predictions:")
for i, (inp, pred) in enumerate(zip(test_inputs, predictions)):
    print(f"x = {inp[0]:.2f}, predicted y = {pred[0]:.2f}, expected y ≈ {3*inp[0]+2:.2f}")

# Get the learned parameters
weights, bias = model.layers[0].get_weights()
print(f"\nLearned parameters:")
print(f"Weight (w): {weights[0][0]:.4f}")
print(f"Bias (b): {bias[0]:.4f}")
print(f"Expected: w=3.0, b=2.0")

print("\nLinear regression model created successfully!")