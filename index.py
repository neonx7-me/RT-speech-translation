from email.mime import text

import speech_recognition as sr
import pyttsx3
from deep_translator import GoogleTranslator

def speak(text,language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if language == "en":
        engine.setProperty('voice',voices[0].id)
    else:
        engine.setProperty('voice',voices[1].id)

    engine.say(text)
    engine.runAndWait()


def speech_to_text():
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 1.2
    
    with sr.Microphone() as source:

        print("🤫 Calibrating for background noise... Please wait.")

# 1-second check to filter out room noise

        recognizer.adjust_for_ambient_noise(source, duration=1)

        print("🎙️ Please speak now in English (You have up to 10 seconds)...")

        try:

# timeout = max time to wait for speech to start

# phrase_time_limit = max duration allowed for the spoken sentence

            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

        except sr.WaitTimeoutError:

            print("❌ No speech detected. Timing out.")

            return ""

    try :
        print("??? Recognizing speech...")
        text = recognizer.recognize_google(audio,language = "en-US")
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Could not understand the audio")
    except sr.RequestError  as e:
        print(f"API Error: {e}")
    return ""   



def translate_text(text, target_language="es"):

    translated = GoogleTranslator(source='auto', target=target_language).translate(text)

    print(f"🔄 Translated text: {translated}")

    return translated

def display_language_options():
    print("Available languages:")
    print("1. Spanish (es)")
    print("2. French (fr)")
    print("3. German (de)")
    print("4. Italian (it)")
    print("5. Portuguese (pt)")
    print("6. Russian (ru)")
    print("7. Chinese (zh-CN)")
    print("8. Japanese (ja)")
    print("9. Korean (ko)")
    print("10. Arabic (ar)")
    print("11. Bengali (bn)")

    choice = input("Please select the target lannguage number(1-11): ")

    language_dict = {
          "1": "es",
          "2": "fr",
          "3": "de",
          "4": "it",
          "5": "pt",
          "6": "ru",
          "7": "zh-CN",
          "8": "ja",
          "9": "ko",
          "10": "ar",
          "11": "bn"
        }
    return language_dict.get(choice, "es")


def main():
    target_language = display_language_options()

    original_text = speech_to_text()

    if original_text:

        translated_text = translate_text(original_text, target_language=target_language)

        speak(translated_text, language=target_language)

    print("✅ Translation spoken out!")

if __name__ == "__main__":
    main()