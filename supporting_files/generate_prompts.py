import json
import os
from collections import Counter

# --- Paths ---
COCO_ANN = "dataset/annotations/instances_val2017.json"
SUBSET_LIST = "dataset/val_subset/subset_list.txt"
OUT_PROMPTS = "dataset/prompts_auto.txt"   # output file
TOP_K = 20   # change to None if you want ALL categories from the subset

# --- Load COCO annotations ---
with open(COCO_ANN, "r") as f:
    coco = json.load(f)

# Build maps
file_to_id = {img["file_name"]: img["id"] for img in coco["images"]}
catid_to_name = {c["id"]: c["name"] for c in coco["categories"]}

# --- Load subset filenames ---
with open(SUBSET_LIST, "r") as f:
    subset_files = [ln.strip() for ln in f if ln.strip()]

# Convert subset filenames → image IDs
subset_ids = set()
missing = []
for fn in subset_files:
    if fn in file_to_id:
        subset_ids.add(file_to_id[fn])
    else:
        missing.append(fn)

if missing:
    print("⚠️ Warning: These subset filenames were not found in COCO annotations:", missing)

# --- Count categories in subset ---
counter = Counter()
for ann in coco["annotations"]:
    if ann["image_id"] in subset_ids:
        counter[ann["category_id"]] += 1

# Map to category names and sort by frequency
cat_counts = [(catid_to_name[cid], cnt) for cid, cnt in counter.items()]
cat_counts.sort(key=lambda x: x[1], reverse=True)

print("\nCategories found in your subset (sorted by frequency):")
for name, cnt in cat_counts:
    print(f"{name}: {cnt}")

# --- Select categories ---
if TOP_K is None:
    selected = [name for name, _ in cat_counts]
else:
    selected = [name for name, _ in cat_counts][:TOP_K]

# --- Save prompts file ---
with open(OUT_PROMPTS, "w") as f:
    for name in selected:
        f.write(name + "\n")

print(f"\n✅ Saved {len(selected)} prompts to {OUT_PROMPTS}")
