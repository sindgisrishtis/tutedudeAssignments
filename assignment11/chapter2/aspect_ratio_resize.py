import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path) 
if img is None: 
 print("Error: Image not loaded for aspect ratio resizing.") 
else: 
 original_height, original_width, _ = img.shape 
 print(f"Original Dimensions: {original_width}x{original_height}") 
 new_width = 400 
 aspect_ratio = original_width / original_height 
 new_height = int(new_width / aspect_ratio) 
 dim_by_width = (new_width, new_height) 
 resized_by_width = cv2.resize(img, dim_by_width, interpolation=cv2.INTER_AREA) 
 new_height_alt = 300 
 aspect_ratio_alt = original_width / original_height 
 new_width_alt = int(new_height_alt * aspect_ratio_alt) 
 dim_by_height = (new_width_alt, new_height_alt) 
 resized_by_height = cv2.resize(img, dim_by_height, interpolation=cv2.INTER_AREA) 
 cv2.imshow('Original', img) 
 cv2.imshow(f'Resized (Width={new_width})', resized_by_width) 
 cv2.imshow(f'Resized (Height={new_height_alt})', resized_by_height) 
 cv2.waitKey(0) 
 cv2.destroyAllWindows()
