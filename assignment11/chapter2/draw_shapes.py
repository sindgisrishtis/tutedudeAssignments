import cv2 
import numpy as np 
img_canvas = np.zeros((500, 500, 3), dtype=np.uint8) 
cv2.rectangle(img_canvas, (50, 50), (200, 200), (0, 255, 0), 3) 
cv2.rectangle(img_canvas, (250, 50), (450, 200), (255, 0, 0), -1) 
cv2.circle(img_canvas, (125, 325), 75, (0, 0, 255), 2) 
cv2.circle(img_canvas, (350, 325), 100, (0, 255, 255), -1) 
cv2.line(img_canvas, (50, 450), (450, 450), (255, 0, 255), 5) 
font = cv2.FONT_HERSHEY_SIMPLEX 
cv2.putText(img_canvas, 'OpenCV Shapes & Text', (10, 40), font, 1, (255, 255, 255), 2, cv2.LINE_AA) 
cv2.putText(img_canvas, 'Hello!', (280, 250), font, 1.5, (0, 165, 255), 3, cv2.LINE_AA) 
cv2.imshow('Shapes and Text', img_canvas) 
cv2.waitKey(0) 
cv2.destroyAllWindows()
