from PIL import ImageGrab

def take_screenshot():
    try:
        img = ImageGrab.grab()
        path = "screenshot.png"
        img.save(path)
        return path
    except:
        return None