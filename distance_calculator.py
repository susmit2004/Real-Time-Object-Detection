
def calculate_distance(focal_length, real_width, box_width):
    """
    Calculate the distance based on the object width in the image.
    - focal_length: Camera focal length (pre-determined or estimated)
    - real_width: Known real width of the object
    - box_width: Width of the bounding box (in pixels)
    """
    if box_width == 0:
        return None  # Avoid division by zero
    distance = (real_width * focal_length) / box_width
    return distance

def estimate_focal_length(known_distance, known_width, box_width):
    """
    Estimate the focal length based on known distance and object size.
    """
    focal_length = (box_width * known_distance) / known_width
    return focal_length