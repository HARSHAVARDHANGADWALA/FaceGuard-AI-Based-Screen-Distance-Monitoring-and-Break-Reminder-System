# distance.py

# Camera calibration values
KNOWN_FACE_WIDTH = 14.0      # Average face width (cm)
FOCAL_LENGTH = 650           # Adjust this later for your camera

def calculate_distance(face_width_pixels):
    """
    Estimate distance between camera and face.
    """
    if face_width_pixels <= 0:
        return 0

    distance = (KNOWN_FACE_WIDTH * FOCAL_LENGTH) / face_width_pixels
    return distance


def get_status(distance):
    """
    Return user status based on distance.
    """

    if distance < 40:
        return "Too Close"

    elif distance > 80:
        return "Too Far"

    else:
        return "Safe"