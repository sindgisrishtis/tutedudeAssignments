import cv2 
import numpy as np 
img = cv2.imread('/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg') 
if img is None: 
 print("Error: Image not loaded for median blur example.") 
 exit() 
noisy_img = np.copy(img) 
num_salt = int(0.01 * img.size) 
coords = [np.random.randint(0, i - 1, num_salt) for i in img.shape] 
noisy_img[coords[0], coords[1], :] = 255 
num_pepper = int(0.01 * img.size) 
coords = [np.random.randint(0, i - 1, num_pepper) for i in img.shape] 
noisy_img[coords[0], coords[1], :] = 0 
median_blurred_img = cv2.medianBlur(noisy_img, 5) 
cv2.imshow('Original Noisy Image', noisy_img) 
cv2.imshow('Median Blurred (5x5)', median_blurred_img) 
cv2.waitKey(0) 
cv2.destroyAllWindows()
