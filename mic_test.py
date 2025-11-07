import speech_recognition as sr
import wikipedia

def recognize_speech():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"✅ You said: {text}")
        return text
    except Exception as e:
        print("❌ Speech not recognized:", e)
        return ""

if __name__ == "__main__":
    query = recognize_speech()
    if query:
        try:
            info = wikipedia.summary(query, sentences=2)
            print("\n🧠 Wikipedia Info:")
            print(info)
        except:
            print("⚠️ Could not find info on Wikipedia.")
