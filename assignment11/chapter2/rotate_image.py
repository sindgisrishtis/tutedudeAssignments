import cv2 
import numpy as np 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for rotation.") 
else: 
 height, width, _ = img.shape 
 center = (width // 2, height // 2) 
 angle = 45 
 scale = 1.0 
 M_45 = cv2.getRotationMatrix2D(center, angle, scale) 
 rotated_45 = cv2.warpAffine(img, M_45, (width, height)) 
 angle_neg = -90 
 scale_half = 0.5 
 M_neg90 = cv2.getRotationMatrix2D(center, angle_neg, scale_half) 
 rotated_neg90 = cv2.warpAffine(img, M_neg90, (width, height)) 
 cv2.imshow('Original', img) 
 cv2.imshow(f'Rotated {angle} degrees', rotated_45) 
 cv2.imshow(f'Rotated {angle_neg} degrees (Scaled)', rotated_neg90) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
