import speech_recognition as sr
import pyttsx3
import wikipedia
from googletrans import Translator

# Force English Wikipedia
wikipedia.set_lang("en")

# Initialize speech engine and translator
engine = pyttsx3.init()
translator = Translator()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak something...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language="en-US")
        print(f"🗣️ You said: {query}\n")
    except:
        print("❌ Sorry, could not recognize your voice.")
        query = ""
    return query.lower()

def get_info(query):
    try:
        page = wikipedia.page(query)
        title = page.title
        summary = wikipedia.summary(query, sentences=3)
        details = page.content[:1500]
        url = page.url
    except wikipedia.DisambiguationError as e:
        try:
            page = wikipedia.page(e.options[0])
            title = page.title
            summary = wikipedia.summary(e.options[0], sentences=3)
            details = page.content[:1500]
            url = page.url
        except:
            title = "Error"
            summary = "Sorry, couldn't get summary."
            details = "Sorry, couldn't get detailed content."
            url = ""
    except:
        title = "Error"
        summary = "Sorry, couldn't get summary."
        details = "Sorry, couldn't get detailed content."
        url = ""
    
    # Translations
    hi_text = translator.translate(summary, dest='hi').text
    fr_text = translator.translate(summary, dest='fr').text
    es_text = translator.translate(summary, dest='es').text

    return {
        "title": title,
        "summary": summary,
        "details": details,
        "url": url,
        "hi": hi_text,
        "fr": fr_text,
        "es": es_text
    }

def main():
    print("🌍 AI Info Assistant – Ask me anything!")
    speak("Hello! Tell me what you want to know.")

    while True:
        query = listen()
        if "stop" in query or "exit" in query:
            speak("Goodbye!")
            break

        if query:
            info = get_info(query)
            print(f"🎯 Title: {info['title']}")
            print(f"🔍 Summary: {info['summary']}")
            print(f"📄 Details: {info['details']}")
            print(f"🌐 URL: {info['url']}")
            print(f"🌐 HI Translation: {info['hi']}")
            print(f"🌐 FR Translation: {info['fr']}")
            print(f"🌐 ES Translation: {info['es']}")
            speak(info['summary'])
        else:
            speak("Please say something.")

if __name__ == "__main__":
    main()
