# Import necessary libraries
import cv2                  # OpenCV for image processing
import numpy as np          # For array operations
from skimage.metrics import structural_similarity as ssim  # For comparing images
from tkinter import Tk, filedialog, Button, Label       # For GUI
from PIL import Image, ImageTk                           # For displaying images in Tkinter

# Global variables to store paths of the two images
img1_path = None
img2_path = None

# -------------------- GUI SETUP --------------------
root = Tk()
root.title("Art Comparison Tool")
root.geometry("600x700")  # Window size


# -------------------- FUNCTIONS --------------------

def load_image(label, img_num):
    """
    Open a file dialog to select an image and display it in the GUI.
    - label: Tkinter Label to show the image
    - img_num: 1 for user's image, 2 for reference image
    """
    global img1_path, img2_path
    path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.png;*.jpeg")])
    if path:
        img = Image.open(path)
        img.thumbnail((250, 250))  # Resize for display
        img_tk = ImageTk.PhotoImage(img)
        label.config(image=img_tk)
        label.image = img_tk  # Keep a reference
        if img_num == 1:
            img1_path = path
        else:
            img2_path = path

def compare_images():
    """
    Compare the two images using SSIM and highlight differences.
    """
    if not img1_path or not img2_path:
        print("Please load both images first!")
        return

    # Load images in grayscale
    img1 = cv2.imread(img1_path, cv2.IMREAD_GRAYSCALE)
    img2 = cv2.imread(img2_path, cv2.IMREAD_GRAYSCALE)

    # Resize img2 to match img1
    img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

    # Calculate SSIM (Structural Similarity Index)
    score, diff = ssim(img1, img2, full=True)
    print(f"Similarity Score: {score*100:.2f}%")

    # Highlight differences
    diff = (diff * 255).astype("uint8")  # Convert to uint8 image
    thresh = cv2.threshold(diff, 200, 255, cv2.THRESH_BINARY_INV)[1]

    img1_small = cv2.resize(img1, (400, 400))
    img2_small = cv2.resize(img2, (400, 400))
    thresh_small = cv2.resize(thresh, (400, 400))

    # Show images and differences
    cv2.imshow("Your Image", img1_small)
    cv2.imshow("Reference Image", img2_small)
    cv2.imshow("Differences", thresh_small)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# -------------------- GUI ELEMENTS --------------------
btn1 = Button(root, text="Load Your Image", command=lambda: load_image(user_label, 1))
btn1.pack(pady=5)
user_label = Label(root)
user_label.pack(pady=5)

btn2 = Button(root, text="Load Reference Image", command=lambda: load_image(ref_label, 2))
btn2.pack(pady=5)
ref_label = Label(root)
ref_label.pack(pady=5)

compare_btn = Button(root, text="Compare Images", command=compare_images)
compare_btn.pack(pady=10)

# Run the Tkinter main loop
root.mainloop()