import cv2
import platform 
import time
import hud_helper
def main():
    print("============================================")
    print("     Lab01: SYSTEM HARDWARE DIAGNOSTICS")
    print("============================================")
    print(f"Operating System: {platform.system()} {platform.release()}")
    print(f"Processor Type:   {platform.processor()}")
    print(f"Python Version:   {sys.version.split()[0]}")
    print("Scanning camera channels (0 to 5) ... ")
    available_cameras = []
    for index in range(6):
        cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
        if cap.isOpened():
            available_cameras.append(index)
            cap.release()
            print(f"Active camera ports detected: {available_cameras}")
            print("============================================")
            camera_idx = available_cameras[0] if len(available_cameras) > 0 else None
            cap = None
            use_fallback = False
            if camera_idx is not None:
                cap = cv2.VideoCapture(camera_idx, cv2.CAP_DSHOW)
                cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            else:
                    print("WARNING: No physical camera detected. Entering simulation mode using sample.jpg.")
                    use_fallback = True
                    prev_time = time.time()
                    fps = 0.0
                    while True:
                        frame_start = time.time()
                        if not use_fallback:
                            ret, frame = cap.read()
                        if not ret:
                            print("Failed to capture frame from camera.")
                            break
                        else:
                            frame = cv2.imread("sample.jpg")
                            if frame is None:
                                print("Error: Could not load fallback 'sample. jpg'. Check file path.")
                                break
                            hud_helper.draw_grid(frame, spacing=60, color=(40, 30, 20), thickness=1)
                            curr_time = time.time()
                            time_diff = curr_time - prev_time
                            prev_time = curr_time
                            if time_diff > 0:
                                fps = 1.0 / time_diff
                                status_text = "CAMERA_OK" if not use_fallback else "SIMULATION"
                                custom_msg = f"ACTIVE PORT: COM{camera_idx}" if not use_fallback else "SOURCE: DISK SOURCE"
                                hud_helper.draw_header(frame, "LAB 01 - Camera & Hardware Scanner HUD", phase_status=status_text, fps=fps, custom_msg=custom_msg)
                                h, w = frame.shape[:2]
                                hud_helper.draw_crosshair(frame, (w // 2, h // 2), size=35, color=hud_helper.COLOR_CYAN)
                                cv2.putText(frame, "STATUS: CALIBRATED", (15, h - 35), cv2.FONT_HERSHEY_SIMPLEX, 0.45, hud_helper.COLOR_GREEN, 1, cv2.LINE_AA)
                                cv2.putText(frame, "PRESS [Q] KEY TO TERMINATE LAB", (15, h - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.4, hud_helper.COLOR_ORANGE, 1, cv2. LINE_AA)
                                hud_helper.draw_bar_gauge(frame, (w - 180, h - 30), (w - 15, h - 15), (int(time.time() * 10) % 100), 100, "SIGNAL STRENGTH", hud_helper.COLOR_CYAN)
                                cv2.imshow("SYSTEM TELEMETRY CONSOLE", frame)
                            if cv2.waitkey(1) & 0xFF == ord('q'):
                                break
                            if cap is not None and cap. isOpened():
                                cap.release
                                cv2.destroyAllWindows ()
                                print("Lab 01 Terminated. Diagnostics Closed.")
if __name__ =="__main__":
    main()
                       
                  