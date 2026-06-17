import cv2
def main():
    print("=============================================")
    print("     PRE-LAB 03: CAMERA HARDWARE SCANNER     ")
    print("=============================================")
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("Error: Could not access camera on index 0.")
        print("Ensure camera is connected and not locked by another program.")
        print("=============================================")
        return
    properties = [("Frame Width (Pixels)", cv2.CAP_PROP_FRAME_WIDTH, "Width of video feed in pixels"),
                  ("Frame Height (Pixels)", cv2.CAP_PROP_FRAME_HEIGHT, "Height of video feed in pixels"),
                  ("Frames Per Second (FPS)", cv2.CAP_PROP_FPS, "Target framerate of stream"),
                  ("Brightness", cv2.CAP_PROP_BRIGHTNESS, "Camera image brightness setting"),
                  ("Contrast", cv2.CAP_PROP_CONTRAST, "Camera image contrast setting"),
                  ("Saturation", cv2.CAP_PROP_SATURATION, "Camera image color saturation setting"),
                  ("Hue", cv2.CAP_PROP_HUE, "Camera image hue setting"),
                  ("Exposure", cv2.CAP_PROP_EXPOSURE, "Exposure time parameter (-1 = auto)"),
                  ("Gain", cv2.CAP_PROP_GAIN, "Camera signal amplification gain")
    ]
    print(f"{'CAMERA PROPERTY':<25} | {'PROP ID':<7} | {'CURRENT VALUE':<13}")
    print("-" * 55)
    for name, prop_id, desc in properties:
        val = cap.get(prop_id)
        print(f"{name:<25} | {prop_id:<7} | {val:<13}")
    print("-" * 55)
    cap.release()
    print("Camera connection successfully closed.")
    print("=============================================")
    print("Pre-Lab 03 Completed. Hardware Diagnostic Done.")
if __name__ =="__main__":
    main()