import tensorflow as tf
import numpy as np
import random
import string

# Generate a random filename
random_filename = 'linear_model_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.py'

# Simple linear regression data
x_train = np.array([1.0, 2.0, 3.0, 4.0, 5.0], dtype=float)
y_train = np.array([2.0, 4.0, 6.0, 8.0, 10.0], dtype=float)

# Define the model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])
])

# Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Train the model
model.fit(x_train, y_train, epochs=500, verbose=0)

# Save the trained model
model.save('simple_linear_model.h5')

# Create the script content as a string
script_content = '''import tensorflow as tf
import numpy as np

# Load the trained model
model = tf.keras.models.load_model('simple_linear_model.h5')

# Example prediction
x_new = np.array([6.0], dtype=float)
prediction = model.predict(x_new)
print(f"Prediction for input {x_new[0]}: {prediction[0][0]}")
'''

# Write the script content to the random file
with open(random_filename, 'w') as f:
    f.write(script_content)

print(f"TensorFlow script generated and saved as: {random_filename}")
print("The trained model is saved as: simple_linear_model.h5")
