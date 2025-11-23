import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) 
if img is None: 
 print("Error: Image not loaded for Canny edge detection.") 
else: 
 edges = cv2.Canny(img, 50, 150) 
 cv2.imshow('Original Grayscale', img) 
 cv2.imshow('Canny Edges', edges) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
