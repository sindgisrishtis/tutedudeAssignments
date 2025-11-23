import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for flipping.") 
else: 
 flipped_h = cv2.flip(img, 1) 
 flipped_v = cv2.flip(img, 0) 
 flipped_hv = cv2.flip(img, -1) 
 cv2.imshow('Original', img) 
 cv2.imshow('Flipped Horizontally', flipped_h) 
 cv2.imshow('Flipped Vertically', flipped_v) 
 cv2.imshow('Flipped Both', flipped_hv) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
