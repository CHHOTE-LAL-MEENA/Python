from PIL import Image, ImageDraw, ImageFilter
import cv2
import numpy as np
import matplotlib.pyplot as plt

def analyze_image(image_path):
    """
    Perform basic image analysis (edge detection, object detection, etc.) on a local image.
    """
    print("\nAnalyzing image locally...")

    # Load image using OpenCV
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Unable to load image.")
        return

    # Convert to grayscale for edge detection
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Perform edge detection
    edges = cv2.Canny(gray_image, 100, 200)

    # Display the original and edge-detected images
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.title("Original Image")
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title("Edge Detection")
    plt.imshow(edges, cmap='gray')
    plt.axis('off')

    plt.tight_layout()
    plt.show()

    # Save edge-detected image
    edge_output_path = "edges.jpg"
    cv2.imwrite(edge_output_path, edges)
    print(f"Edge detection results saved in {edge_output_path}")


def remove_background(image_path):
    """
    Remove the background of an image using a simple thresholding technique.
    """
    print("\nRemoving background locally...")

    # Load image using OpenCV
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Unable to load image.")
        return

    # Convert to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply a binary threshold to separate foreground and background
    _, mask = cv2.threshold(gray_image, 240, 255, cv2.THRESH_BINARY_INV)

    # Invert the mask
    mask = cv2.bitwise_not(mask)

    # Apply the mask to the original image
    result = cv2.bitwise_and(image, image, mask=mask)

    # Save the result
    output_path = "background_removed.png"
    cv2.imwrite(output_path, result)
    print(f"Background removal results saved in {output_path}")

    # Display the result
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.title("Original Image")
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title("Background Removed")
    plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    plt.axis('off')

    plt.tight_layout()
    plt.show()


def main():
    # Path to the image file
    image_path = "street.jpeg"  # Replace with your image path

    # Analyze the image
    analyze_image(image_path)

    # Remove the background
    remove_background(image_path)


if __name__ == "__main__":
    main()