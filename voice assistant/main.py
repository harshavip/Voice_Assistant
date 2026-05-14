"""
Beast Voice Assistant
=====================
Install:
pip install speechrecognition pyttsx3 requests pyaudio pywhatkit pyautogui

Run:
python beast.py
"""

import re
import sys
import os
import requests
import webbrowser
import subprocess
import speech_recognition as sr
import pyttsx3
import pywhatkit
import pyautogui
import time
import psutil
import datetime
from openai import OpenAI
from ddgs import DDGS
from bs4 import BeautifulSoup


# ───────── CONFIG ─────────

ASSISTANT_PASSWORD = "hello"
client = OpenAI(
    api_key="",                 # add groq api key
    base_url="https://api.groq.com/openai/v1"
)
# ───────── TEXT TO SPEECH ─────────
#engine = pyttsx3.init()
#engine.setProperty("rate", 165)


def speak(text):
    print(f"Beast: {text}")
    try:
        tts = pyttsx3.init()
        tts.setProperty("rate", 165)
        tts.say(text)
        tts.runAndWait()
        tts.stop()
    except Exception:
        pass


# ───────── SPEECH RECOGNITION ─────────
r = sr.Recognizer()
r.pause_threshold = 0.5
r.dynamic_energy_threshold = True


def listen():
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.3)

        try:
            audio = r.listen(source, timeout=6, phrase_time_limit=8)
            text = r.recognize_google(audio, language="en-IN")
            return text.lower().strip()
        except:
            return None


# ───────── SECURITY ─────────
def authorize_user():
    speak("Authorization required. Please say the access password")
    for _ in range(3):
        password = listen()
        if not password:
            speak("I did not hear anything")
            time.sleep(0.2)
            continue
        print("Heard password:", password)
        if password == ASSISTANT_PASSWORD:
            speak("Access granted. Welcome back")
            return True
        else:
            speak("Incorrect password")
    speak("Authorization failed. Shutting down")
    time.sleep(0.1)
    sys.exit()

# ───────── OPEN APPS ─────────
def open_apps(command):
    if command.startswith("open "):
        app = command.replace("open ", "").strip()
        # engine.stop()
        system_apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "cmd": "cmd.exe"
        }

        if app in system_apps:
            os.startfile(system_apps[app])
            #engine.stop()
            print("Beast: Opening..")
            #engine.say("Opening")
            #engine.runAndWait()'''
            return f"opening {app}"

        try:
            subprocess.Popen(app)
            return f"Opening {app}"
        except:
            pass

        webbrowser.open(f"https://www.google.com/search?q={app}")
        #engine.say(f"{app} not found. Searching on the web")
        return f"{app} not found. Searching on the web"

    return None


# ───────── COMMAND HANDLER ─────────
def handle_commands(text):
    # play youtube
    if text.startswith("play "):
        #engine.stop()
        song = text.replace("play ", "").strip()
        pywhatkit.playonyt(song)
        #engine.say(f"Playing on YouTube")
        #engine.runAndWait()
        return f"playing {song} on youtube"

    # google search
    elif text.startswith("search for "):
        #engine.stop()
        query = text.replace("search for ", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        #engine.say(f"Searching for {query}")
        #engine.runAndWait()
        return f"Searching Google for {query}"

    # ask AI
    elif "ask AI" in text:
        question = text.replace("ask AI", "").strip()
        return answer_this(question)

    # tab controls
    elif "close tab" in text:
        #engine.stop()
        #engine.say("closing tab")
        pyautogui.hotkey("ctrl", "w")
        #engine.runAndWait()
        return "Closing tab"

    elif "new tab" in text:
        #engine.stop()
        #engine.say("opening tab")
        pyautogui.hotkey("ctrl", "t")
        #engine.runAndWait()
        return "Opening new tab"

    elif "next tab" in text:
        #engine.stop()
        #engine.say("Switching tab")
        pyautogui.hotkey("ctrl", "tab")
        #engine.runAndWait()
        return "Switching tab"

    elif "previous tab" in text:
        #engine.stop()
        #engine.say("Going to previous tab")
        pyautogui.hotkey("ctrl", "shift", "tab")
        #engine.runAndWait()
        return "Going to previous tab"

    # volume control
    elif "volume up" in text:
        pyautogui.press("volumeup")
        return "Volume increased"

    elif "volume down" in text:
        pyautogui.press("volumedown")
        return "Volume decreased"

    elif "mute volume" in text:
        pyautogui.press("volumemute")
        return "Volume muted"

    # time
    elif any(w in text for w in ["time", "current time", "what time"]):
        now = datetime.datetime.now()
        #engine.say(f"The time is {now.strftime('%I:%M %p')}")
        #engine.runAndWait()
        return f"The time is {now.strftime('%I:%M %p')}"

    # date
    elif any(w in text for w in ["date", "today", "today's date"]):
        now = datetime.datetime.now()
        #engine.say(f"Today is {now.strftime('%A, %d %B %Y')}")
        return f"Today is {now.strftime('%A, %d %B %Y')}"

        # Disk space
    elif any(w in text for w in ["disk space", "storage", "hard drive", "available space", "free space"]):
        disk = get_disk_space()
        if disk:
            return f"Disk: {disk['total']:.1f} GB total, {disk['free']:.1f} GB free, {disk['used']:.1f} GB used ({disk['percentage']:.1f}% full)"
        return "Could not read disk space"

    # CPU
    elif ("cpu" in text or "processor" in text) and "program" not in text:
        cpu = get_cpu_info()
        if cpu:
            return f"CPU usage is {cpu['usage']}% with {cpu['cores']} cores"
        return "Could not read CPU info"

    # RAM
    elif ("ram" in text or ("memory" in text and "how much" in text)) and "program" not in text:
        ram = get_ram_info()
        if ram:
            return f"RAM: {ram['total']:.1f} GB total, {ram['used']:.1f} GB used, {ram['available']:.1f} GB available ({ram['percent']}% usage)"
        return "Could not read RAM info"

    # Battery
    elif "battery" in text:
        battery = get_battery_info()
        if battery:
            return f"Battery: {battery['percent']}%, {battery['status']}"
        #engine.say("Could not read battery info")
        #engine.runAndWait()
        return "Could not read battery info"

    # Latest News
    elif ("news" in text or "headlines" in text) and len(text.split()) <= 3:
        news = get_latest_news()

        if news:
            speak("Here are the latest news headlines")

            for headline in news:
                speak(headline)

            return "Reading latest news"
        else:
            speak("Sorry, I could not fetch the news")
            return "News fetch failed"

    # return to previous app
    elif "return" in text or "go back" in text or "previous app" in text:
        pyautogui.hotkey("alt", "tab")
        #engine.say("Switching to previous app")
        return "Switching to previous app"

    return None


# ───────── SYSTEM INFO FUNCTIONS ─────────

def get_disk_space():
    try:
        disk = psutil.disk_usage('/')
        return {
            "total": disk.total / (1024 ** 3),
            "used": disk.used / (1024 ** 3),
            "free": disk.free / (1024 ** 3),
            "percentage": disk.percent
        }
    except:
        return None


def get_cpu_info():
    try:
        return {
            "usage": psutil.cpu_percent(interval=1),
            "cores": psutil.cpu_count()
        }
    except:
        return None


def get_ram_info():
    try:
        ram = psutil.virtual_memory()
        return {
            "total": ram.total / (1024 ** 3),
            "used": ram.used / (1024 ** 3),
            "available": ram.available / (1024 ** 3),
            "percent": ram.percent
        }
    except:
        return None


def get_battery_info():
    try:
        battery = psutil.sensors_battery()
        if battery:
            return {
                "percent": battery.percent,
                "status": "Charging" if battery.power_plugged else "Not Charging"
            }
        return None
    except:
        return None

# ───────── NEWS FUNCTION ─────────
def get_latest_news():
    try:
        api_key = ""        #add news api key

        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"

        response = requests.get(url)
        data = response.json()

        articles = data["articles"][:5]

        news = []

        for i, article in enumerate(articles, 1):
            title = article["title"]
            news.append(f"News {i}: {title}")

        return news

    except:
        return None

def search_web(query):
    try:
        # Step 1: Get top URL from DuckDuckGo
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            if not results:
                return None
            top_url = results[0]["href"]

        # Step 2: Silently fetch that webpage (no browser opens)
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(top_url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        # Step 3: Extract clean text
        paragraphs = soup.find_all("p")
        text = " ".join([p.get_text() for p in paragraphs[:6]])
        text = re.sub(r"\s+", " ", text).strip()

        return text if text else results[0]["body"]

    except:
        # fallback to snippet if webpage fetch fails
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=3))
                if results:
                    return " ".join([r["body"] for r in results[:2]])
        except:
            return None

history = [
    {"role": "system", "content": "You are Beast, a fast and smart voice assistant."}
]

def answer_this(query):
    # General knowledge - answer directly without web search
    general_keywords = ["what is", "what are", "how to", "how does", "explain", "define", "difference between", "why is"]
    is_general = any(phrase in query.lower() for phrase in general_keywords)

    web_info = None if is_general else search_web(query)

    if web_info:
        final_query = f"""You are Beast, a smart voice assistant. Answer the question below in 2-3 short sentences.
Question: {query}
Web data: {web_info}
- Always give a direct confident answer
- Never say 'not specified' or 'not mentioned' or 'data does not contain'
- If web data is unclear, use your own knowledge to fill the gap
Answer:"""
    else:
        final_query = f"""You are Beast, a smart voice assistant. Answer this question confidently in 2-3 short sentences using your own knowledge.
Never say you don't know. Always give the best possible answer.
Question: {query}
Answer:"""

    history.append({"role": "user", "content": final_query})

    try:
        models = [
            "llama-3.1-8b-instant",

            "llama-3.3-70b-versatile",
            "meta-llama/llama-4-scout-17b-16e-instruct"
        ]

        response = None
        for model_name in models:
            try:
                response = client.chat.completions.create(
                    model=model_name,
                    messages=history[-10:],
                    temperature=0.7
                )
                break
            except:
                continue

        if response is None:
            return "All AI models are currently unavailable. Please try again later."

        answer = response.choices[0].message.content
        answer = re.sub(r"[*_`#]", "", answer)

        history.append({"role": "assistant", "content": answer})

        return answer

    except Exception as e:
        return f"AI error: {e}"
# ───────── MAIN PROGRAM ─────────
def main():
    print("=" * 40)
    print("Beast Voice Assistant")
    print("Say exit to stop")
    print("=" * 40)

    authorize_user()
    # engine.stop()
    print("Beast: Hey! I'm Beast. What's up")
    speak("Hey! I'm Beast. What's up")
    #engine.runAndWait()

    while True:
        text = listen()

        if not text:
            print("No command detected")
            continue

        print("You:", text)

        if any(w in text for w in ["exit", "bye", "quit"]):
            print("Goodbye")
            speak("Goodbye")
            time.sleep(0.8)
            return "Goodbye"

        app = open_apps(text)
        if app is not None:
            speak(app)
            #engine.stop()
            #engine.say(app)
            #engine.runAndWait()
            continue

        cmd = handle_commands(text)
        if cmd:
            print(f"Beast: {cmd}")
            speak(cmd)
            #engine.say(f"{cmd}")
            #engine.runAndWait()
            continue

        reply = answer_this(text)
        speak(reply)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped")
        sys.exit()
