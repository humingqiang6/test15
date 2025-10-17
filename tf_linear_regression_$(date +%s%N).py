import tensorflow as tf
import numpy as np
from datetime import datetime
import os

def create_simple_linear_regression():
    """
    Creates a simple linear regression model using TensorFlow
    """
    # Generate simple sample data
    X = np.array([[1.0], [2.0], [3.0], [4.0], [5.0]], dtype=np.float32)
    y = np.array([[3.0], [5.0], [7.0], [9.0], [11.0]], dtype=np.float32)  # y = 2x + 1
    
    # Create a simple model
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(1,))
    ])
    
    # Compile the model
    model.compile(optimizer='sgd',  # Using SGD for faster convergence
                  loss='mean_squared_error',
                  metrics=['mae'])
    
    # Train the model for fewer epochs
    print("Training the model...")
    history = model.fit(X, y, epochs=10, verbose=1)
    
    # Print final loss
    final_loss = history.history['loss'][-1]
    print(f"Final loss: {final_loss}")
    
    # Test the model
    test_x = np.array([[6.0], [7.0]], dtype=np.float32)
    predictions = model.predict(test_x)
    print(f"Test predictions: {predictions.flatten()}")
    print(f"Expected values: [13.0, 15.0] (approximately)")
    
    return model

def main():
    # Set random seed for reproducibility
    tf.random.set_seed(42)
    np.random.seed(42)
    
    # Create the model
    model = create_simple_linear_regression()
    
    # Generate a random filename based on current time
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    model_filename = f"linear_model_{timestamp}.h5"
    
    # Save the model
    model.save(model_filename)
    print(f"Model saved as {model_filename}")

if __name__ == "__main__":
    main()