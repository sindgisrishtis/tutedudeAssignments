import cv2 
import numpy as np 

image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) 

if img is None: 
    print("Error: Image not loaded for Sobel/Laplacian.") 
else: 
    # Sobel in X direction
    sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3) 
    sobelx = np.uint8(np.absolute(sobelx)) 

    # Sobel in Y direction
    sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3) 
    sobely = np.uint8(np.absolute(sobely)) 

    # Combined Sobel
    sobel_combined = cv2.addWeighted(sobelx, 0.5, sobely, 0.5, 0) 

    # Laplacian
    laplacian = cv2.Laplacian(img, cv2.CV_64F) 
    laplacian = np.uint8(np.absolute(laplacian)) 

    cv2.imshow('Original Grayscale', img) 
    cv2.imshow('Sobel X', sobelx) 
    cv2.imshow('Sobel Y', sobely) 
    cv2.imshow('Sobel Combined', sobel_combined) 
    cv2.imshow('Laplacian', laplacian) 

    cv2.waitKey(0) 
    cv2.destroyAllWindows()
