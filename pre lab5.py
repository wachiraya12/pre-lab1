import cv2
import numpy as np
def main():
    print("============================================")
    print("     PRE-LAB 05: KEYBOARD INPUT SCANNER     ")
    print("============================================")
    print("Instruct: Focus the OpenCV GUI window and press keys.")
    print("Terminal logs will report ASCII values.")
    print("Press [q] or [ESC] inside display window to terminate.")
    print("--------------------------------------------")
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    use_fallback = not cap.isOpened()
    if use_fallback:
        print("WARNING: Webcam not detected. Running input scanner on fallback sample image.")
    while True:
        if not use_fallback:
            ret, frame = cap.read()
            if not ret:
                break
        else:
            frame = cv2.imread("sample.jpg")
            if frame is None:
                break
            h, w = frame. shape[ : 2]
            cv2.putText(frame, "INTERACTIVE INPUT WINDOW", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(frame, "FOCUS THIS WINDOW AND PRESS KEYS", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
            cv2.putText(frame, "PRESS [ESC] OR [Q] TO EXIT", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 165, 255), 1, cv2.LINE_AA)
            cv2.imshow("KEYBOARD INPUT CAPTURE CONSOLE", frame)
            key_raw = cv2.waitkey(30)
            if key_raw != -1:
                key_code = key_raw & exFF
                if 32 <= key_code <= 126:
                    char_representation = f"' {chr(key_code)}'"
                else:
                    char_representation = "CONTROL KEY"
                    print(f"Key Intercepted: Code = {key_code :<3} | Character = {char_representation}")
                    if key_code == ord('q') or key_code == 27:
                        print("Exit signal received.")
                        break
    if not use_fallback:
        cap.release()
        cv2.destroyALLWindows()
if __name__ =="__main__":
    main()