import cv2 
import numpy as np 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for shifting.") 
else: 
 height, width, _ = img.shape 
 tx, ty = 100, 50 
 M = np.float32([[1, 0, tx], [0, 1, ty]]) 
 shifted_img = cv2.warpAffine(img, M, (width, height)) 
 cv2.imshow('Original', img) 
 cv2.imshow(f'Shifted by ({tx},{ty})', shifted_img) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
