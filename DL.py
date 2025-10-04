# Import libraries
import cv2  # Assuming OpenCV for image handling
from tensorflow.keras.models import load_model  # Adjust for your framework

# Define function to pre-process image (replace with your specific logic)
def pre_process_image(image_path):
  image = cv2.imread(image_path)
  # Resize, normalize, convert color space etc. based on your model's requirements
  image = cv2.resize(image, (224, 224))  # Example resize to 224x224
  image = image.astype('float32') / 255.0  # Example normalization
  return image

# Load your pre-trained model
model = load_model('C:\Users\likhi\OneDrive\Desktop\ECS-2\DL.pt')  # Adjust path and file extension

# Load the image
image_path = 'C:\Users\likhi\OneDrive\Desktop\Apple_Healthy (1).jpg'  # Adjust path and file format
image = pre_process_image(image_path)

# Expand dimensions for the model (if applicable)
image = np.expand_dims(image, axis=0)  # Add extra dimension for batch size

# Make prediction
prediction = model.predict(image)

# Handle the prediction based on your model's output (classification, segmentation etc.)
if model.output_shape[-1] > 1:  # Multi-class classification
  predicted_class = np.argmax(prediction[0])
  print(f"Predicted class: {predicted_class}")
else:  # Example: Binary classification
  predicted_proba = prediction[0][0]
  print(f"Probability of class 1: {predicted_proba}")
