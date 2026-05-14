# Beast Voice Assistant

A fast, AI-powered voice assistant for Windows. Beast listens to your voice, understands commands, controls your system, searches the web, and answers questions — all powered by Groq's LLM API and local speech recognition.

---

## Features

- **Voice authentication** — password-protected access on startup
- **App control** — open Notepad, Calculator, Paint, CMD, or any installed app
- **Browser & tab control** — open tabs, switch tabs, close tabs, search Google
- **Media** — play YouTube videos by voice
- **System info** — CPU usage, RAM, disk space, battery level
- **Date & time** — tell current time and date
- **Volume control** — volume up / down / mute
- **Latest news** — reads top 5 headlines from India (via NewsAPI)
- **AI answers** — answers general knowledge and factual questions via Groq LLM
- **Web search** — fetches and summarizes live web results for current queries
- **Conversation memory** — keeps last 10 turns of context for natural follow-ups

---
voice assistant/

├── Documents/
            └──mini.pdf
            └──Finalppt.pdf
├── Softwares/
                └──python-3.11.6-amd64.exe
                └──VSCodeUserSetup-x64-1.107.1.exe
                └──pycharm-2025.3.1.exe            
├── Sourcecode/
                └──main.py                   
│
├── README.md                 Markdown README
├── README.txt                Plain text README
├── requirements.txt          Python package list
└── setup.bat                 One-click setup script

## Prerequisites

- **Windows 10 or 11** (required — uses Windows-specific APIs and `os.startfile`)
- **Python 3.9 or higher**
- **A working microphone**
- **Internet connection** (for Groq API, NewsAPI, DuckDuckGo web search, and YouTube)

---

## Setup Instructions

## STEP1  — Run SETUP.bat (run this ONCE only)

This step installs Python packages required for the Voice Assistant
and prepares the system.

1. Go to the main project folder:
   VOICE BASED VIRTUAL ASISTANT

2. Double-click: setup.bat

3. A command prompt window will open.

4. It will automatically:

   * Upgrade pip
   * Install all required Python libraries from requirements.txt

5. Wait until you see:
   "Setup completed"

6. Press any key to close the window.

You only need to run setup.bat once.

---

## STEP2  — Run the Project

1. Open Command Prompt in the project folder

2. Run:
   python "Source Code\main.py"

3. The Voice Assistant will start.

---

## NOTES:

* Make sure Python 3.11+ is installed

* While installing Python, select:
  ✔ Add Python to PATH

* Internet connection is required (for API-based AI responses)

* If any module error occurs, run:
  python -m pip install -r requirements.txt

---


### Step 3— Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

---

### Step 4— Install dependencies



If you do not have a `requirements.txt` yet, install the packages manually:

```bash
pip install openai SpeechRecognition pyttsx3 pywhatkit pyautogui psutil requests beautifulsoup4 duckduckgo-search
```

You also need PyAudio for the microphone to work:

```bash
pip install pyaudio
```

> **Note:** If `pyaudio` fails to install, download the matching `.whl` file from [https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install it with `pip install <filename>.whl`.

---

### Step 5 — Get a Groq API key

1. Go to [https://console.groq.com](https://console.groq.com) and sign up for a free account.
2. Create an API key from the dashboard.
3. Open `beast.py` and paste your key here:

class OpenAI:
pass

```python
client = OpenAI(
    api_key="YOUR_GROQ_API_KEY_HERE",   # <-- paste your key
    base_url="https://api.groq.com/openai/v1"
)
```

---

### Step 6 — Get a NewsAPI key (for news headlines)

1. Go to [https://newsapi.org](https://newsapi.org) and register for a free account.
2. Copy your API key.
3. In `beast.py`, find the `get_latest_news()` function and replace the key:

```python
api_key = "YOUR_NEWSAPI_KEY_HERE"
```

---

### Step 7 — Set your access password

The assistant requires a voice password on startup. The default password is:

```
hello
```

To change it, edit this line near the top of `main.py`:

```python
ASSISTANT_PASSWORD = "hello"   # change to any single word or phrase
```

---

## Running the Assistant

```bash
python beast.py
```

On startup, Beast will prompt you to say your access password. After three failed attempts it shuts down automatically.

Once authenticated, speak naturally. Beast listens continuously until you say **"exit"**, **"bye"**, or **"quit"**.

---

## Voice Commands Reference

| What you say | What happens |
|---|---|
| `open notepad` | Opens Notepad |
| `open calculator` | Opens Calculator |
| `open <app name>` | Tries to launch the app, or searches Google |
| `play <song name>` | Plays on YouTube |
| `search for <query>` | Opens Google search in browser |
| `what time is it` | Reads the current time |
| `today's date` | Reads today's date |
| `battery` | Reports battery level and status |
| `cpu usage` | Reports CPU usage and core count |
| `ram` | Reports RAM usage |
| `disk space` | Reports disk usage |
| `news` | Reads top 5 Indian news headlines |
| `volume up / down / mute` | Controls system volume |
| `new tab` | Opens a new browser tab |
| `close tab` | Closes the current browser tab |
| `next tab` | Switches to the next tab |
| `previous tab` | Switches to the previous tab |
| `return` / `go back` | Switches to the previous application (Alt+Tab) |
| `ask AI <question>` | Forces an AI-only answer (skips web search) |
| Any other question | Searches the web and answers via Groq LLM |
| `exit` / `bye` / `quit` | Shuts down the assistant |

---

## How It Works

```
You speak
    │
    ▼
SpeechRecognition (Google STT, en-IN)
    │
    ▼
Command router
    ├── System command?  → handle_commands()  → pyttsx3 TTS
    ├── Open app?        → open_apps()         → pyttsx3 TTS
    └── General query?   → answer_this()
                              │
                              ├── General knowledge? → Groq LLM directly
                              └── Current/factual?   → DuckDuckGo + BeautifulSoup
                                                          → Groq LLM with web context
                                                              → pyttsx3 TTS
```

**AI model priority** (Groq, tried in order):
1. `llama-3.1-8b-instant` — fastest
2. `llama-3.3-70b-versatile` — more capable
3. `meta-llama/llama-4-scout-17b-16e-instruct` — fallback

---

## Troubleshooting

**"No module named 'pyaudio'"**
Install PyAudio manually using the `.whl` method described in Step 3.

**Microphone not detected**
Make sure your microphone is set as the default recording device in Windows Sound Settings.

**"Authorization failed" on startup**
The assistant did not hear your password clearly. Speak clearly in a quiet environment and use the exact word set as `ASSISTANT_PASSWORD`.

**Groq API errors**
Check that your API key is correct and you have not exceeded the free tier rate limits. Visit [https://console.groq.com](https://console.groq.com) to check usage.

**News not loading**
Your NewsAPI free key is limited to 100 requests per day. If exceeded, the news feature will silently fail and Beast will say it could not fetch the news.

**YouTube not playing**
`pywhatkit` opens YouTube in your default browser. Make sure a browser is installed and set as default.

**Speech not recognized**
Google STT requires an internet connection. If you are offline, recognition will fail silently and the assistant will print "No command detected".

---

## Dependencies

| Package | Purpose |
|---|---|
| `openai` | Groq API client (OpenAI-compatible) |
| `SpeechRecognition` | Microphone input and Google STT |
| `pyttsx3` | Offline text-to-speech |
| `pyaudio` | Microphone hardware access |
| `pywhatkit` | YouTube playback |
| `pyautogui` | Keyboard shortcuts and volume control |
| `psutil` | CPU, RAM, disk, battery info |
| `requests` | HTTP requests (NewsAPI, web fetch) |
| `beautifulsoup4` | Web page text extraction |
| `duckduckgo-search` | Web search without an API key |

---

## Notes

- Beast is designed for **Windows only**. The `os.startfile()` and `pyautogui` hotkeys are Windows-specific.
- All speech recognition goes through **Google's online STT service** — an internet connection is required for listening.
- The Groq API is **free** up to generous rate limits for personal use.
- Conversation history is kept **in memory only** and resets each time you run the script.

---

