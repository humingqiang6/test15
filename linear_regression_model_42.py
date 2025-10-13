import tensorflow as tf
import numpy as np

# Generate some dummy data for linear regression y = 2x + 1 + noise
np.random.seed(42)
X = np.random.rand(100, 1).astype(np.float32)
y = 2 * X.squeeze() + 1 + 0.1 * np.random.randn(100).astype(np.float32)

# Create a simple Sequential model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=(1,))
])

# Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Train the model
print("Training the model...")
model.fit(X, y, epochs=100, verbose=0)

# Print final weights
final_weights = model.get_weights()
print(f"Final weight: {final_weights[0][0][0]:.4f}")
print(f"Final bias: {final_weights[1][0]:.4f}")

# Make a prediction
sample_input = np.array([[0.5]], dtype=np.float32)
prediction = model.predict(sample_input, verbose=0)
print(f"Prediction for input {sample_input[0][0]:.4f}: {prediction[0][0]:.4f}")