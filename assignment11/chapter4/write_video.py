import cv2 

output_filename = 'output_webcam_video.avi' 
frame_width = 640 
frame_height = 480 
fps = 20 

# Define codec (XVID is fine for AVI)
fourcc = cv2.VideoWriter_fourcc(*'XVID') 
out = cv2.VideoWriter(output_filename, fourcc, fps, (frame_width, frame_height)) 

# Open webcam
cap = cv2.VideoCapture(0) 

if not cap.isOpened(): 
    print("Error: Could not open webcam.") 
    exit() 

print(f"Recording video to '{output_filename}'... Press 'q' to stop recording.") 

while True: 
    ret, frame = cap.read() 

    if not ret: 
        print("Failed to grab frame from webcam. Exiting...") 
        break 

    # Resize frame
    frame_resized = cv2.resize(frame, (frame_width, frame_height)) 

    # Write frame to output file
    out.write(frame_resized) 

    # Show recording preview
    cv2.imshow('Recording Webcam Feed', frame_resized) 

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break 

# Release everything
cap.release() 
out.release() 
cv2.destroyAllWindows() 

print(f"Video recording finished. Saved to '{output_filename}'")
