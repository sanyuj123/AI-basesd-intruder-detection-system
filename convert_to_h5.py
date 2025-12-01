from tensorflow import keras
import os

# Path to the SavedModel directory
saved_model_dir = os.path.join(os.getcwd(), 'mask_detector.model')

# Load the SavedModel
model = keras.models.load_model(saved_model_dir, compile=False)

# Save as .h5 file
model.save(os.path.join(os.getcwd(), 'mask_detector.h5'))

print('Model converted to mask_detector.h5')
