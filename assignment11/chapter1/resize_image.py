import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for resizing.") 
else: 
 height, width, _ = img.shape 
 print(f"Original Dimensions: {width}x{height}") 
 fixed_size = (300, 200) 
 resized_img_fixed = cv2.resize(img, fixed_size, interpolation=cv2.INTER_AREA) 
 print(f"Resized to Fixed Dimensions: {resized_img_fixed.shape[1]}x{resized_img_fixed.shape[0]}") 
 scaled_img_half = cv2.resize(img, (0,0), fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA) 
 print(f"Resized by Scaling Factor (0.5): {scaled_img_half.shape[1]}x{scaled_img_half.shape[0]}") 
 cv2.imshow('Original', img) 
 cv2.imshow('Resized Fixed', resized_img_fixed) 
 cv2.imshow('Resized Half', scaled_img_half) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
