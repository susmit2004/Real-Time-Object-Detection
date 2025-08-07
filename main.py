
import cv2
from yolo_model import load_yolo_model, detect_objects
from distance_calculator import calculate_distance

# Initialize constants
KNOWN_DISTANCE = 50  # Known distance to the object (in cm)
KNOWN_WIDTH = 20     # Known width of the object (in cm)

# Manually calibrated focal length; you may need to calibrate this for your setup
FOCAL_LENGTH = 500   # Adjust based on your camera calibration

def main():
    # Load YOLO model
    model = load_yolo_model()
    
    # Initialize video capture
    cap = cv2.VideoCapture(0)  # '0' for default camera

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Detect objects
        results = detect_objects(model, frame)

        # Process detection results
        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])  # Get bounding box coordinates
                box_width = x2 - x1  # Width of the bounding box

                # Get the label for the detected object
                label = result.names[int(box.cls[0])]  # Get class name

                # Calculate distance
                distance = calculate_distance(FOCAL_LENGTH, KNOWN_WIDTH, box_width)

                # Display bounding box and distance
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                display_label = f"{label}: {distance:.2f} cm" if distance else f"{label}: Unknown distance"
                cv2.putText(frame, display_label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Display the frame
        cv2.imshow("Object Detection and Distance Estimation", frame)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()

            