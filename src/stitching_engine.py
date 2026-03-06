import cv2
import numpy as np
import os

def stitch_images(img1_path, img2_path):
    print(f"Stitching {img1_path} and {img2_path}...")
    img1 = cv2.imread(img1_path)
    img2 = cv2.imread(img2_path)

    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    # 1. Detect Features (SIFT)
    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(gray1, None)
    kp2, des2 = sift.detectAndCompute(gray2, None)

    # 2. Match Features (FLANN)
    index_params = dict(algorithm=1, trees=5)
    search_params = dict(checks=50)
    flann = cv2.FlannBasedMatcher(index_params, search_params)
    matches = flann.knnMatch(des1, des2, k=2)

    # 3. Filter Matches (Lowe's Ratio Test)
    good = []
    for m, n in matches:
        if m.distance < 0.7 * n.distance:
            good.append(m)

    if len(good) > 10:
        src_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)

        # 4. Calculate Homography
        H, _ = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)

        # 5. Warp and Stitch
        width = img1.shape[1] + img2.shape[1]
        height = max(img1.shape[0], img2.shape[0])
        result = cv2.warpPerspective(img2, H, (width, height))
        result[0:img1.shape[0], 0:img1.shape[1]] = img1

        return result
    else:
        print("Not enough overlap to stitch!")
        return None

if __name__ == "__main__":
    # Test it on the first two keyframes
    img_a = "../data/filtered_keyframes/keyframe_000.jpg"
    img_b = "../data/filtered_keyframes/keyframe_001.jpg"
    
    # We will run this once we drop some test images in the folder!
    print("Stitching Engine Ready.")