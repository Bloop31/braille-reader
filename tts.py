import pyttsx3

def speak(text):
    if text.strip() == "":
        return

    print("Speaking:", text)

    engine = pyttsx3.init()   # reinitialize every time
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)

    engine.say(text)
    engine.runAndWait()
    engine.stop()   # VERY IMPORTANT