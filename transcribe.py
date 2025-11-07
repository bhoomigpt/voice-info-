import speech_recognition as sr
from textblob import TextBlob

# Initialize recognizer
r = sr.Recognizer()

# Audio file path
audio_file = sr.AudioFile(r"C:\Users\HP\Documents\Sound Recordings\Recording.wav")

# Load and record audio
with audio_file as source:
    print("Audio load ho raha hai...")
    audio_data = r.record(source)

# Transcription
try:
    print("Transcription start...")
    text = r.recognize_google(audio_data)
    print("Transcription result:")
    print(text)

    # Sentiment analysis
    blob = TextBlob(text)
    print("\nSentiment Analysis:")
    print("Polarity:", blob.sentiment.polarity)
    print("Subjectivity:", blob.sentiment.subjectivity)

except sr.UnknownValueError:
    print("Audio samajh nahi aaya")
except sr.RequestError as e:
    print(f"Request error: {e}")
