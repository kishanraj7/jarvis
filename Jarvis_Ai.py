import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import openai
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    """This function speaks the audio passed to it."""
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    """Wishes the user based on the time."""
    hour = datetime.datetime.now().hour
    if 4 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    elif 18 <= hour < 20:
        speak("Good Evening!")
    else:
        speak("Good Night")

    speak("I am Jarvis Sir. Please tell me how can I help you")


def takeCommand():
    """This function listens to the user's voice command."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print(e)
        # speak("Sorry, I couldn't understand that.")
        return "None"
    return query


def searchGoogle(query):
    """Searches Google for the given query."""
    query = query.replace("google", "").replace("search", "").strip()
    if query:
        speak(f"Searching Google for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
    else:
        speak("What would you like me to search for?")


def openWebsite(website):
    """Opens the specified website in the default web browser."""
    webbrowser.open(website)


def playMusic():
    """Plays music from the specified directory."""
    music_dir = 'D:\\Non Critical\\songs\\Favorite Songs2'
    songs = os.listdir(music_dir)
    print(songs)
    os.startfile(os.path.join(music_dir, songs[0]))


def getTime():
    """Tells the current time."""
    strTime = datetime.datetime.now().strftime("%H:%M:%S")
    speak(f"Sir, the time is {strTime}")


def openCodeEditor():
    """Opens Visual Studio Code."""
    speak("Opening VS Code Right Now ")
    os.system(" code")

def introduceMe():
        """Asks the user for their name and introduces them."""
        speak("Can I know your name?")
        name = takeCommand()
        if name != "None":
            speak(f"Hello {name}, nice to meet you!")
            return name
        else:
            speak("I didn't catch your name. Please try again.")
            return introduceMe()
def sendEmail(to, content):
    """Sends an email to the specified recipient."""
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('anonymous.833993@gmail.com', 'ThunderBolt779')
        server.sendmail('anonymous.833993@gmail.com', to, content)
        server.close()
        speak("Email has been sent!")
    except Exception as e:
        print(e)
        speak("Sorry, I am not able to send this email")

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()

        if 'search' in query or 'on google' in query:
            searchGoogle(query)

        elif 'open youtube' in query:
            openWebsite("youtube.com")

        elif 'open google' in query:
            openWebsite("google.com")

        elif 'open insta' in query:
            openWebsite("https://www.instagram.com/")

        elif 'play music' in query:
            playMusic()

        elif 'time' in query:
            getTime()

        elif 'open vs code' in query:
            openCodeEditor()

        elif 'email' or 'write an email' in query:
            speak("Whom Should I Write?")
            a = takeCommand().lower()
            to =f"{a}@gmailcom"
            speak("What Should I Say?")
            content = takeCommand()
            sendEmail(to, content)

        elif 'exit' or 'bye' or 'goodbye' in query:
            speak("Goodbye Sir!")
            speak("I Am Happy To Help You Sir, Please Call Me Again When Needed")
            exit()
        elif 'introduce me' in query:
            user_name = introduceMe()

        else:
            speak("No query matched")
