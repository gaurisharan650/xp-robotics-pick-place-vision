from perception import detect_object
from motion import pick, place

def main():
    print("=== Vision Based Pick and Place System ===")

    detected = detect_object()

    if detected:
        pick()
        place()
        print("Task completed successfully")
    else:
        print("No object detected")

if __name__ == "__main__":
    main()
