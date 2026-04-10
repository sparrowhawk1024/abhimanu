import cv2
from skimage.metrics import structural_similarity as ssim
import numpy as np

def calculate_ui_drift(img_before_path, img_after_path):
    """
    Analyzes visual changes in the UI using SSIM.
    Returns a drift score where 1.0 is no change and <0.9 is a likely vuln.
    """
    # Load images in grayscale for faster processing on 12GB RAM
    img_a = cv2.imread(img_before_path, cv2.IMREAD_GRAYSCALE)
    img_b = cv2.imread(img_after_path, cv2.IMREAD_GRAYSCALE)

    if img_a is None or img_b is None:
        return 1.0 # No comparison possible

    # Resize to match if necessary
    if img_a.shape != img_b.shape:
        img_b = cv2.resize(img_b, (img_a.shape[1], img_a.shape[0]))

    # Calculate SSIM
    score, _ = ssim(img_a, img_b, full=True)
    return score