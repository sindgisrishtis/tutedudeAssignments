import cv2 
image_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter1/sample_image.jpg' 
img = cv2.imread(image_path, cv2.IMREAD_COLOR) 
if img is None: 
 print("Error: Image not loaded for writing.") 
else: 
 output_path_png = 'output_image.png' 
 cv2.imwrite(output_path_png, img) 
 print(f"Image saved as {output_path_png}") 
 img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
 output_path_gray_jpg = 'grayscale_output.jpg' 
 cv2.imwrite(output_path_gray_jpg, img_gray) 
 print(f"Grayscale image saved as {output_path_gray_jpg}") 
