import json
import os

# Paths
COCO_ANN_FILE = "dataset/annotations/instances_val2017.json"   # full COCO annotations
SUBSET_LIST = "dataset/val_subset/subset_list.txt"                       # 100 image filenames
OUTPUT_FILE = "dataset/annotations/instances_val_subset.json" # filtered annotations

# Step 1: Load subset image IDs
with open(SUBSET_LIST, "r") as f:
    subset_filenames = [line.strip() for line in f.readlines()]

# Extract COCO image IDs (e.g., "000000123456.jpg" → 123456)
subset_ids = set(int(name.split(".")[0]) for name in subset_filenames)

# Step 2: Load COCO annotations
with open(COCO_ANN_FILE, "r") as f:
    coco_data = json.load(f)

# Step 3: Filter images
images_subset = [img for img in coco_data["images"] if img["id"] in subset_ids]

# Step 4: Filter annotations
annotations_subset = [ann for ann in coco_data["annotations"] if ann["image_id"] in subset_ids]

# Step 5: Create new COCO JSON
coco_subset = {
    "info": coco_data["info"],
    "licenses": coco_data["licenses"],
    "categories": coco_data["categories"],
    "images": images_subset,
    "annotations": annotations_subset
}

# Step 6: Save to file
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
with open(OUTPUT_FILE, "w") as f:
    json.dump(coco_subset, f)

print(f"✅ Filtered annotations saved to {OUTPUT_FILE}")
print(f"Images: {len(images_subset)}, Annotations: {len(annotations_subset)}")
