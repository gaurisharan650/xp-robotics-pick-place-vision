import time

def pick():
    print("[Motion] Moving to object")
    time.sleep(1)
    print("[Motion] Closing gripper")
    time.sleep(1)

def place():
    print("[Motion] Moving to place position")
    time.sleep(1)
    print("[Motion] Opening gripper")
    time.sleep(1)
