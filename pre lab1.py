import cv2
import sys
def main():
    print("=================================================")
    print("     PRE-LAB 01: OPENCV TERMINAL DIAGNOSTICS     ")
    print("=================================================")
    print(f"Python Executable: {sys.executable}")
    print(f"Python Version:    {sys.version.split() [0]}")
    print(f"OpenCV Version:    {cv2.__version__}")
    thread_count = cv2.getNumThreads()
    print(f"Thread Limit:      {thread_count} CPU Threads")
    optimizations_enabled = cv2.useOptimized()
    print(f"Optimizations:     {optimizations_enabled} (Active)")
    print("=================================================")
    print("Press Enter to dump detailed OpenCV compilation parameters ... ")
    input()
    build_info = cv2.getBuildInformation()
    print(build_info)
    print("=================================================")
    print("Pre-Lab 01 Completed. Version Chech Passed.")
if __name__ =="__main__":
    main()
