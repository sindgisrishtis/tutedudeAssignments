import cv2 
# Path to your image file 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
# Read the image in color mode 
img_color = cv2.imread(image_path, cv2.IMREAD_COLOR) 
# Read the image in grayscale mode 
img_gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) 
# Check if images were loaded successfully 
if img_color is None: 
 print(f"Error: Could not read the image from {image_path}. Please check the path and file.") 
else: 
 print(f"Color Image Shape: {img_color.shape}") # (height, width, channels) 
 print(f"Grayscale Image Shape: {img_gray.shape}") # (height, width) 
 # Display the images 
 cv2.imshow('Original Color Image', img_color) 
 cv2.imshow('Grayscale Image', img_gray) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
