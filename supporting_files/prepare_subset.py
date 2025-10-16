#!/usr/bin/env python3
import os
import random
import shutil
import argparse

def is_image_file(fn):
    return fn.lower().endswith(('.jpg', '.jpeg', '.png'))

def main():
    parser = argparse.ArgumentParser(description="Create a random image subset from COCO val2017")
    parser.add_argument('--src', type=str, default='dataset/val2017', help='Source folder with images')
    parser.add_argument('--dst', type=str, default='dataset/val_subset', help='Destination folder for subset')
    parser.add_argument('--num', type=int, default=100, help='Number of images to sample')
    parser.add_argument('--seed', type=int, default=42, help='Random seed for reproducibility')
    parser.add_argument('--save-list', type=str, default='subset_list.txt', help='Filename to save chosen image names (saved inside dst)')
    args = parser.parse_args()

    src = os.path.abspath(args.src)
    dst = os.path.abspath(args.dst)

    if not os.path.isdir(src):
        raise SystemExit(f"ERROR: source folder does not exist: {src}\nMake sure you downloaded and extracted val2017 into this path.")

    # collect only image files
    all_files = [f for f in os.listdir(src) if is_image_file(f)]
    if not all_files:
        raise SystemExit(f"No image files found in {src}. Check that images exist and have .jpg/.jpeg/.png extensions.")

    if args.num > len(all_files):
        raise SystemExit(f"Requested {args.num} images but only found {len(all_files)} images in {src}. Reduce --num or check source folder.")

    random.seed(args.seed)
    sample_images = random.sample(all_files, args.num)

    os.makedirs(dst, exist_ok=True)

    print(f"Copying {len(sample_images)} images from\n  {src}\n to\n  {dst}\n(Seed={args.seed})")
    for i, fname in enumerate(sample_images, 1):
        shutil.copy2(os.path.join(src, fname), os.path.join(dst, fname))
        if i % 20 == 0 or i == len(sample_images):
            print(f"  copied {i}/{len(sample_images)}")

    list_path = os.path.join(dst, args.save_list)
    with open(list_path, 'w') as f:
        f.write("\n".join(sample_images))
    print(f"\nSaved list of selected images to: {list_path}")
    print("Done.")
    
if __name__ == "__main__":
    main()
