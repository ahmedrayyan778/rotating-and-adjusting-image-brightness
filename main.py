import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread('example.jpeg')

# Check if the image loaded successfully
if image is None:
    print("Error: Could not load image. Make sure 'example.jpg' is in the same folder.")
    exit()

# Convert BGR to RGB for proper display in matplotlib
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Show original image
plt.imshow(image_rgb)
plt.title("Original Image")
plt.axis('off')
plt.show()

# Rotate the image by 45 degrees
(h, w) = image.shape[:2]
center = (w // 2, h // 2)

# Get rotation matrix and apply rotation
M = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))

# Convert rotated image to RGB and display
rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image (45°)")
plt.axis('off')
plt.show()

# Increase brightness by adding 50 to all pixels
brightness_matrix = np.ones(image.shape, dtype="uint8") * 50
brighter = cv2.add(image, brightness_matrix)

# Convert brighter image to RGB and display
brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.title("Brighter Image (+50)")
plt.axis('off')
plt.show()