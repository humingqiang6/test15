import tensorflow as tf
import numpy as np

# Simple linear regression example
def main():
    # Create simple dataset: y = 2x + 1
    X = np.array([[1.0], [2.0], [3.0], [4.0]], dtype=np.float32)
    y = np.array([[3.0], [5.0], [7.0], [9.0]], dtype=np.float32)  # y = 2x + 1
    
    # Define the model
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(1,))
    ])
    
    # Compile the model
    model.compile(optimizer='sgd', loss='mean_squared_error')
    
    # Train the model briefly
    model.fit(X, y, epochs=5, verbose=0)
    
    # Test prediction
    prediction = model.predict(np.array([[5.0]], dtype=np.float32), verbose=0)
    print(f"Prediction for x=5.0: {prediction[0][0]}")
    print(f"Expected: approximately 11.0 (since 2*5+1=11)")
    
    # Save the model
    model.save('simple_linear_model.h5')
    print("Model saved as simple_linear_model.h5")

if __name__ == "__main__":
    main()
