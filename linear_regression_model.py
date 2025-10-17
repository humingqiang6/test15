import tensorflow as tf
import numpy as np
import os
from datetime import datetime

def create_linear_regression_model():
    """
    Creates a simple linear regression model using TensorFlow
    """
    # Generate sample data
    X = np.random.randn(100, 1).astype(np.float32)
    y = 2 * X + 1 + 0.1 * np.random.randn(100, 1).astype(np.float32)  # y = 2x + 1 + noise
    
    # Create the model
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(1,))
    ])
    
    # Compile the model
    model.compile(optimizer='adam',
                  loss='mean_squared_error',
                  metrics=['mae'])
    
    # Train the model
    print("Training the model...")
    history = model.fit(X, y, epochs=100, verbose=0)
    
    # Print final loss
    final_loss = history.history['loss'][-1]
    print(f"Final loss: {final_loss}")
    
    # Test the model
    test_x = np.array([[0.5], [1.0], [-0.5]], dtype=np.float32)
    predictions = model.predict(test_x)
    print(f"Test predictions: {predictions.flatten()}")
    
    return model

def main():
    # Set random seed for reproducibility
    tf.random.set_seed(42)
    np.random.seed(42)
    
    # Create the model
    model = create_linear_regression_model()
    
    # Generate a random filename based on current time
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    random_filename = f"linear_model_{timestamp}.h5"
    
    # Save the model
    model.save(random_filename)
    print(f"Model saved as {random_filename}")
    
    # Also save the script with a random name
    script_content = '''import tensorflow as tf
import numpy as np
import os
from datetime import datetime

def create_linear_regression_model():
    """
    Creates a simple linear regression model using TensorFlow
    """
    # Generate sample data
    X = np.random.randn(100, 1).astype(np.float32)
    y = 2 * X + 1 + 0.1 * np.random.randn(100, 1).astype(np.float32)  # y = 2x + 1 + noise
    
    # Create the model
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(1,))
    ])
    
    # Compile the model
    model.compile(optimizer='adam',
                  loss='mean_squared_error',
                  metrics=['mae'])
    
    # Train the model
    print("Training the model...")
    history = model.fit(X, y, epochs=100, verbose=0)
    
    # Print final loss
    final_loss = history.history['loss'][-1]
    print(f"Final loss: {final_loss}")
    
    # Test the model
    test_x = np.array([[0.5], [1.0], [-0.5]], dtype=np.float32)
    predictions = model.predict(test_x)
    print(f"Test predictions: {predictions.flatten()}")
    
    return model

def main():
    # Set random seed for reproducibility
    tf.random.set_seed(42)
    np.random.seed(42)
    
    # Create the model
    model = create_linear_regression_model()
    
    # Generate a random filename based on current time
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    random_filename = f"linear_model_{timestamp}.h5"
    
    # Save the model
    model.save(random_filename)
    print(f"Model saved as {random_filename}")

if __name__ == "__main__":
    main()
'''
    
    # Generate a random script name with timestamp
    script_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    random_script_filename = f"tf_linear_regression_{script_timestamp}.py"
    
    with open(random_script_filename, 'w') as f:
        f.write(script_content)
    
    print(f"Script saved as {random_script_filename}")

if __name__ == "__main__":
    main()