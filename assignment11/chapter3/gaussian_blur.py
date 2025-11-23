import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for Gaussian blur.") 
else: 
 blurred_img = cv2.GaussianBlur(img, (5, 5), 0) 
 more_blurred_img = cv2.GaussianBlur(img, (15, 15), 0) 
 cv2.imshow('Original', img) 
 cv2.imshow('Gaussian Blurred (5x5)', blurred_img) 
 cv2.imshow('Gaussian Blurred (15x15)', more_blurred_img) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
