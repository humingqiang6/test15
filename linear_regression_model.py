import tensorflow as tf
import numpy as np
import os
from datetime import datetime

def create_linear_regression_model():
    """
    Creates a simple linear regression model using TensorFlow
    """
    # Generate sample data for linear regression: y = 2x + 1 + noise
    num_samples = 1000
    X = np.random.randn(num_samples, 1).astype(np.float32)
    y = 2 * X + 1 + 0.1 * np.random.randn(num_samples, 1).astype(np.float32)
    
    # Create a simple model: single dense layer (linear: y = wx + b)
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(1,))
    ])
    
    # Compile the model with optimizer, loss function, and metrics
    model.compile(
        optimizer='adam',
        loss='mean_squared_error',
        metrics=['mae']
    )
    
    # Display model architecture
    print("Model Architecture:")
    model.summary()
    
    # Train the model
    print("\nTraining the model...")
    history = model.fit(X, y, epochs=50, verbose=0, validation_split=0.2)
    
    # Print final loss
    print(f"Final training loss: {history.history['loss'][-1]:.4f}")
    print(f"Final validation loss: {history.history['val_loss'][-1]:.4f}")
    
    # Test the model with a sample prediction
    test_input = np.array([[1.0], [2.0], [3.0]], dtype=np.float32)
    predictions = model.predict(test_input)
    print(f"\nSample predictions for {test_input.flatten()}: {predictions.flatten()}")
    
    return model

def save_model_with_random_name(model):
    """
    Saves the model to a Python file with a randomly generated name
    """
    # Generate a random filename based on current time
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    random_filename = f"linear_regression_model_{timestamp}.py"
    
    # Create the full path
    file_path = os.path.join("/workspace", random_filename)
    
    # Create the model script content
    model_script = '''import tensorflow as tf
import numpy as np

def load_and_test_model():
    # Generate sample data for linear regression: y = 2x + 1 + noise
    num_samples = 100
    X = np.random.randn(num_samples, 1).astype(np.float32)
    y = 2 * X + 1 + 0.1 * np.random.randn(num_samples, 1).astype(np.float32)
    
    # Create the same model architecture
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(1,))
    ])
    
    # Compile the model
    model.compile(
        optimizer='adam',
        loss='mean_squared_error',
        metrics=['mae']
    )
    
    # Train the model briefly
    print("Training model...")
    model.fit(X, y, epochs=10, verbose=0)
    
    # Show sample predictions
    test_input = np.array([[0.5], [1.0], [1.5]], dtype=np.float32)
    predictions = model.predict(test_input)
    print(f"Sample predictions: {predictions.flatten()}")
    
    return model

if __name__ == "__main__":
    model = load_and_test_model()
    print("Linear regression model completed successfully!")
'''
    
    # Write the script to the file
    with open(file_path, 'w') as f:
        f.write(model_script)
    
    print(f"Model script saved to: {file_path}")
    return file_path

if __name__ == "__main__":
    print("Creating linear regression model...")
    model = create_linear_regression_model()
    
    print("\nSaving model script with random name...")
    saved_file = save_model_with_random_name(model)
    
    print(f"\nModel script successfully saved as: {saved_file}")