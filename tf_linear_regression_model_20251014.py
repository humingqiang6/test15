import tensorflow as tf
import numpy as np

# Generate dummy data for demonstration
# Features (X) and labels (y) with a linear relationship y = 2 * X + 1 plus some noise
X = np.random.rand(100, 1).astype(np.float32)
y = 2 * X.squeeze() + 1 + np.random.randn(100).astype(np.float32) * 0.1

# Define the model: A simple linear layer (y = W * x + b)
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=(1,))
])

# Compile the model with an optimizer and loss function
model.compile(optimizer='sgd', loss='mean_squared_error')

# Print a summary of the model
print("Model Summary:")
model.summary()

# Train the model
print("\nTraining the model...")
model.fit(X, y, epochs=50, verbose=0)

# Get the final weights and bias
W, b = model.layers[0].get_weights()
print(f"\nLearned parameters: W (weight) = {W[0][0]:.4f}, b (bias) = {b[0]:.4f}")

# Make a prediction on a new sample
new_X = np.array([[0.5]], dtype=np.float32)
predicted_y = model.predict(new_X)
print(f"\nPrediction for X={new_X[0][0]}: y={predicted_y[0][0]:.4f}")