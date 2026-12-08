import datetime
import urllib.parse
import webbrowser
import pyttsx3
import speech_recognition as sr


engine = pyttsx3.init()


def speak(text):
 
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


def listen():
    
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        # Adjusts for background noise to improve accuracy
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            print("Recognizing...")
            command = recognizer.recognize_google(audio)
            print(f"User: {command}")
            return command.lower()
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            
            speak("Sorry, I didn't catch that. Could you please repeat?")
            return ""
        except sr.RequestError:
            speak("Sorry, my speech recognition service is currently unavailable.")
            return ""


def run_assistant():
   
    speak("Voice assistant activated. How can I help you?")

    while True:
        command = listen()

        if not command:
            continue

       
        if "hello" in command or "hi" in command:
            speak("Hello! How can I assist you today?")

        
        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}.")

       
        elif "date" in command:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {current_date}.")

        elif "search" in command:
            # Extract the topic after the word "search" or "search for"
            topic = command.replace("search for", "").replace("search", "").strip()
            if not topic:
                speak("What would you like me to search for?")
                topic = listen()

            if topic:
                speak(f"Searching Google for {topic}.")
                encoded_query = urllib.parse.quote(topic)
                webbrowser.open(f"https://google.com{encoded_query}")

       
        elif "exit" in command or "stop" in command or "bye" in command:
            speak("Goodbye! Have a great day.")
            break

       
        else:
            speak(
                "I'm not sure how to help with that yet. Try asking for the time, date, or a web search."
            )


if __name__ == "__main__":
    run_assistant()
