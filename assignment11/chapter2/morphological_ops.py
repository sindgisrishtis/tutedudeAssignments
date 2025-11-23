import cv2 
import numpy as np 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) 
if img is None: 
 print("Error: Image not loaded for morphological operations.") 
else: 
 _, binary_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY) 
 kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5)) 
 eroded_img = cv2.erode(binary_img, kernel, iterations=1) 
 dilated_img = cv2.dilate(binary_img, kernel, iterations=1) 
 opened_img = cv2.morphologyEx(binary_img, cv2.MORPH_OPEN, kernel) 
 closed_img = cv2.morphologyEx(binary_img, cv2.MORPH_CLOSE, kernel) 
 cv2.imshow('Original Binary', binary_img) 
 cv2.imshow('Eroded', eroded_img) 
 cv2.imshow('Dilated', dilated_img) 
 cv2.imshow('Opened', opened_img) 
 cv2.imshow('Closed', closed_img) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
