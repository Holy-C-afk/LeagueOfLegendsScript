import pyautogui
import time
import pygetwindow as gw

print("Script running... Press Ctrl+C to stop.")

# Find and focus on League of Legends window
print("Looking for League of Legends window...")
try:
    # Try different possible window titles for League of Legends
    lol_window = None
    possible_titles = ["League of Legends", "League of Legends (TM) Client", "Riot Client"]
    
    for title in possible_titles:
        windows = gw.getWindowsWithTitle(title)
        if windows:
            lol_window = windows[0]
            break
    
    if lol_window:
        lol_window.activate()
        print(f"Focused on window: {lol_window.title}")
        time.sleep(1)  # Give time for window to focus
    else:
        print("League of Legends window not found, continuing anyway...")
        
except Exception as e:
    print(f"Could not focus League of Legends window: {e}")
    print("Continuing anyway...")

# First, look for and click the League of Legends icon
print("Looking for League of Legends icon...")
while True:
    try:
        lol_icon_location = pyautogui.locateCenterOnScreen("LolIcon.png", confidence=0.8)
        if lol_icon_location:
            pyautogui.click(lol_icon_location)
            print("Clicked League of Legends icon!")
            time.sleep(3)  # Wait for the application to load
            break
    except pyautogui.ImageNotFoundException:
        pass  # Image not found, continue searching
    except Exception as e:
        print(f"Error looking for LolIcon: {e}")
        # Try without confidence parameter as fallback
        try:
            lol_icon_location = pyautogui.locateCenterOnScreen("LolIcon.png")
            if lol_icon_location:
                pyautogui.click(lol_icon_location)
                print("Clicked League of Legends icon!")
                time.sleep(3)
                break
        except:
            pass
    time.sleep(1)

# Second, look for and click "Find Match"
print("Looking for Find Match button...")
while True:
    try:
        find_match_location = pyautogui.locateCenterOnScreen("FindMatch.png", confidence=0.8)
        if find_match_location:
            pyautogui.click(find_match_location)
            print("Clicked Find Match button!")
            break
    except pyautogui.ImageNotFoundException:
        pass  # Image not found, continue searching
    except Exception as e:
        print(f"Error looking for FindMatch: {e}")
        # Try without confidence parameter as fallback
        try:
            find_match_location = pyautogui.locateCenterOnScreen("FindMatch.png")
            if find_match_location:
                pyautogui.click(find_match_location)
                print("Clicked Find Match button!")
                break
        except:
            pass
    time.sleep(1)

# Now wait for "Accept Match" to appear and click it
print("Waiting for Accept Match popup...")
while True:
    try:
        accept_match_location = pyautogui.locateCenterOnScreen("AcceptMatch.png", confidence=0.8)
        if accept_match_location:
            pyautogui.click(accept_match_location)
            print("Clicked Accept Match button!")
            break
    except pyautogui.ImageNotFoundException:
        pass  # Image not found, continue searching
    except Exception as e:
        print(f"Error looking for AcceptMatch: {e}")
        # Try without confidence parameter as fallback
        try:
            accept_match_location = pyautogui.locateCenterOnScreen("AcceptMatch.png")
            if accept_match_location:
                pyautogui.click(accept_match_location)
                print("Clicked Accept Match button!")
                break
        except:
            pass
    time.sleep(1)
