import cv2 

video_path = '/Users/srishtisindgi/tutedudeAssignments/assignment11/chapter4/sample_video.mov' 

# Create VideoCapture object
cap = cv2.VideoCapture(video_path)

# Check if video opened successfully
if not cap.isOpened(): 
    print(f"Error: Could not open video source at {video_path}") 
    exit() 

print("Reading video... Press 'q' to quit.")

# Read frames in a loop
while True: 
    ret, frame = cap.read() 

    # If frame not grabbed, end of video
    if not ret: 
        print("End of video stream or error reading frame.") 
        break 

    # Display the frame
    cv2.imshow('Video Frame', frame) 

    # Quit if 'q' is pressed
    if cv2.waitKey(25) & 0xFF == ord('q'): 
        break 

# Release resources
cap.release() 
cv2.destroyAllWindows()
