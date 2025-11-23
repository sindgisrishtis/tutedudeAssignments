import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for bilateral filter.") 
else: 
 bilateral_filtered_img = cv2.bilateralFilter(img, 9, 75, 75) 
 cv2.imshow('Original', img) 
 cv2.imshow('Bilateral Filtered', bilateral_filtered_img) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
