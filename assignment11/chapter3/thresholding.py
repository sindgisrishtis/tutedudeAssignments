import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) 
if img is None: 
 print("Error: Image not loaded for thresholding.") 
else: 
 thresh_val = 127 
 max_val = 255 
 _, th_binary = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_BINARY) 
 _, th_binary_inv = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_BINARY_INV) 
 _, th_trunc = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_TRUNC) 
 _, th_tozero = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_TOZERO) 
 _, th_tozero_inv = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_TOZERO_INV) 
 ret_otsu, th_otsu = cv2.threshold(img, 0, max_val, cv2.THRESH_BINARY + cv2.THRESH_OTSU) 
 print(f"Otsu's Threshold: {ret_otsu}") 
 cv2.imshow('Original Grayscale', img) 
 cv2.imshow('Binary', th_binary) 
 cv2.imshow('Binary Inverse', th_binary_inv) 
 cv2.imshow('Trunc', th_trunc) 
 cv2.imshow('To Zero', th_tozero) 
 cv2.imshow('To Zero Inverse', th_tozero_inv) 
 cv2.imshow('Otsu Binarization', th_otsu) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
