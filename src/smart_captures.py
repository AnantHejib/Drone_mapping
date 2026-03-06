import cv2
import os

def filter_blurry_frames(input_folder, output_folder, threshold=100.0):
    print(f"Scanning raw captures in: {input_folder}")
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    valid_frames = 0
    for filename in sorted(os.listdir(input_folder)):
        if filename.endswith((".jpg", ".png", ".jpeg")):
            filepath = os.path.join(input_folder, filename)
            image = cv2.imread(filepath)
            
            # Convert to grayscale to check for sharpness
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Calculate the variance of the Laplacian (Measure of blurriness)
            fm = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            if fm > threshold:
                print(f"[{filename}] is SHARP (Score: {fm:.2f}) -> Saving Keyframe.")
                out_path = os.path.join(output_folder, f"keyframe_{valid_frames:03d}.jpg")
                cv2.imwrite(out_path, image)
                valid_frames += 1
            else:
                print(f"[{filename}] is BLURRY (Score: {fm:.2f}) -> Dropped.")

    print(f"Filtering complete. Saved {valid_frames} solid keyframes.")

if __name__ == "__main__":
    # Point the script to your data folders
    RAW_DATA = "../data/raw_captures"
    FILTERED_DATA = "../data/filtered_keyframes"
    
    # Run the filter
    filter_blurry_frames(RAW_DATA, FILTERED_DATA)