import tensorflow as tf
import random
import string

# Generate a random filename
random_filename = 'linear_model_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.py'

# Define the model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])
])

# Save the untrained model
model.save('simple_linear_model.h5')

# Create the script content as a string
script_content = '''import tensorflow as tf
import numpy as np

# Load the model
model = tf.keras.models.load_model('simple_linear_model.h5')

# Example prediction (on an untrained model, this will be random)
x_new = np.array([6.0], dtype=float)
prediction = model.predict(x_new)
print(f"Prediction for input {x_new[0]}: {prediction[0][0]}")
'''

# Write the script content to the random file
with open(random_filename, 'w') as f:
    f.write(script_content)

print(f"TensorFlow script generated and saved as: {random_filename}")
print("The model is saved as: simple_linear_model.h5")
