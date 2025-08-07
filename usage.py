import os
import random
import shutil

# Define paths
train_images_dir = 'data/train'  # Path to training images
train_masks_dir = 'data/train_masks'   # Path to training masks
val_images_dir = 'data/val_images'     # Path to save validation images
val_masks_dir = 'data/val_masks'       # Path to save validation masks

# Create validation directories if they don't exist
os.makedirs(val_images_dir, exist_ok=True)
os.makedirs(val_masks_dir, exist_ok=True)

# Get list of all image files in the training directory
image_files = [f for f in os.listdir(train_images_dir) if f.endswith('.jpg')]  # Filter only .jpg files
random.seed(42)  # Set a seed for reproducibility
selected_images = random.sample(image_files, 50)  # Randomly select 50 images

# Move selected images and corresponding masks to validation directories
for image_name in selected_images:
    # Construct the corresponding mask filename
    mask_name = image_name.replace('.jpg', '_mask.gif')  # Replace .jpg with _mask.gif

    # Paths for the image and mask
    image_path = os.path.join(train_images_dir, image_name)
    mask_path = os.path.join(train_masks_dir, mask_name)

    # Check if the mask file exists
    if not os.path.exists(mask_path):
        print(f"Mask file not found for image {image_name}. Skipping...")
        continue

    # Paths for the destination
    val_image_path = os.path.join(val_images_dir, image_name)
    val_mask_path = os.path.join(val_masks_dir, mask_name)

    # Move the files
    shutil.move(image_path, val_image_path)
    shutil.move(mask_path, val_mask_path)

print(f"Moved {len(selected_images)} images and masks to validation folders.")