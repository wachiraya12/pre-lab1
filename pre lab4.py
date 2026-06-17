import cv2
import numpy as np
def main():
    print("==============================================")
    print("     PRE-LAB 04: TERMINAL ASCII HISTOGRAM     ")
    print("==============================================")
    img = cv2.imread(r"C:\Users\HP\Pictures\sample.jpg.jpg")
    if img is None:
        print("Error: Could not load sample.jpg. Check file directory.")
        return
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
    block_size = 16
    collapsed_hist = []
    for i in range(16):
        start_bin = i * block_size
        end_bin = start_bin + block_size
        sum_val = np.sum(hist[start_bin:end_bin])
        collapsed_hist.append(sum_val)
    max_count = max(collapsed_hist)
    max_bar_width = 40
    print("Grayscale Intensity Range | Distribution Histogram (ASCII)")
    print("-" * 65)
    for idx, count in enumerate(collapsed_hist):
        start_val = idx * block_size
        end_val = start_val + block_size - 1
        if max_count > 0:
            bar_len = int((count / max_count) * max_bar_width)
        else:
            bar_len = 0
        bar_str = "#" * bar_len
        print(f" {start_val:03d} to {end_val:03d} intensity | [{bar_str :<40}] {int(count):,} px")
    print("-" * 65)
    print("Pre-Lab 04 Completed. Grayscale Sprectrum Analysed.")
    print("==============================================")
if __name__ =="__main__":
    main()