import cv2


def extract_and_enhance_signature(image_path, output_path):
    """
    Extracts a signature/writing from an image and enhances its contrast
    onto a pure white background.

    Args:
        image_path (str): The path to the input image file.
        output_path (str): The path to save the processed image.
    """
    try:
        # 1. Load the image
        img = cv2.imread(image_path)
        if img is None:
            print(f"Error: Could not open or find the image at {image_path}")
            return

        # 2. Convert to Grayscale
        # Grayscale simplifies the image data for processing
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # 3. Apply Gaussian Blur
        # Blur reduces noise and makes the thresholding more effective
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        # 4. Adaptive Thresholding
        # This is the key step to separate the dark writing from the background.
        # ADAPTIVE_THRESH_GAUSSIAN_C calculates the threshold for small
        # regions, which handles uneven lighting better than a single global threshold.
        # THRESH_BINARY_INV means dark pixels (writing) become white (255)
        # and light pixels (background) become black (0).
        thresh = cv2.adaptiveThreshold(
            blurred,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            3,  # Block size (neighborhood size)
            2  # Constant to subtract from the mean
        )

        # 5. Invert the image
        # To get black writing on a white background, we invert the result
        # of the THRESH_BINARY_INV from step 4.
        # Now, writing is black (0) and background is white (255).
        final_image = cv2.bitwise_not(thresh)

        # 6. Save the result
        cv2.imwrite(output_path, final_image)
        print(f"Successfully processed image saved to: {output_path}")

    except Exception as e:
        print(f"An error occurred: {e}")
