import cv2
import numpy as np
def main():
    print("============================================")
    print("     PRE-LAB 02: PIXEL MATRIX INSPECTOR     ")
    print("============================================")
    img = cv2.imread(r"C:\Users\HP\Pictures\sample.jpg.jpg")
    if img is None:
        print("Error: Could not load sample.jpg. Ensure it exists in the folder.")
        return
    height, width, channels = img.shape
    print(f"Matrix Dimension: {width} x {height} Pixels")
    print(f"Color Channels : {channels} (BGR Format)")
    print(f"Data Class Type : {img.dtype}")
    print("--------------------------------------------")
    cx, cy = width // 2, height // 2
    bgr_pixel = img[cy, cx]
    print(f"Pixel at Center Coordinate (X: {cx}, Y: {cy}):")
    print(f" Blue Intensity : {bgr_pixel[0]}")
    print(f" Green Intensity : {bgr_pixel[1]}")
    print(f" Red Intensity: {bgr_pixel[2]}")
    print("--------------------------------------------")
    sub_matrix = img[cy-2:cy+3, cx-2:cx+3]
    print("Raw 5x5 BGR Pixel Matrix Sliced from Center Area:")
    print(sub_matrix)
    print("--------------------------------------------")
    img[cy, cx-10:cx+10] = [0, 0, 255]
    img[cy-10:cy+10, cx] = [0, 0, 255]
    print("Image modified by direct matrix manipulation.")
    output_name = "pixel_inspected.jpg"
    cv2.imwrite(output_name, img)
    print(f"Inspected image output successfully saved to '{output_name} '")
    print("--------------------------------------------")
    print("Pre-Lab 02 Completed. Matrix Analysis Finished.")
if __name__ =="__main__":
    main()