import cv2
import numpy as np

# Load image
img = cv2.imread("Bhagya.jpg")

# Resize for better display
img = cv2.resize(img, (600, 600))

# -------------------------------
# 1. CARTOON EFFECT
# -------------------------------

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply median blur
blur = cv2.medianBlur(gray, 7)

# Edge detection
edges = cv2.adaptiveThreshold(
    blur, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    9, 9
)

# Smooth colors
color = cv2.bilateralFilter(img, 9, 250, 250)

# Combine edges and color
cartoon = cv2.bitwise_and(color, color, mask=edges)

# -------------------------------
# 2. PENCIL SKETCH EFFECT
# -------------------------------

# Invert grayscale image
inv = 255 - gray

# Blur inverted image
blur2 = cv2.GaussianBlur(inv, (21, 21), 0)

# Invert blurred image
invblur = 255 - blur2

# Sketch creation
sketch = cv2.divide(gray, invblur, scale=256)

# -------------------------------
# 3. COLORED SKETCH EFFECT
# -------------------------------

colored_sketch = cv2.stylization(img, sigma_s=60, sigma_r=0.5)

# -------------------------------
# Display Results
# -------------------------------

cv2.imshow("Original Image", img)
cv2.imshow("Cartoon Image", cartoon)
cv2.imshow("Pencil Sketch", sketch)
cv2.imshow("Colored Artistic Sketch", colored_sketch)

cv2.waitKey(0)
cv2.destroyAllWindows()