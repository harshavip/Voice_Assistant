============================================================
  BEAST VOICE ASSISTANT
  AI-powered voice assistant for Windows
  Version 1.0
============================================================

  Beast listens to your voice, understands commands,
  controls your system, searches the web, and answers
  questions — powered by Groq LLM and Google Speech
  Recognition.

  Features:
    - Voice password authentication on startup
    - Open apps, browser tabs, and websites
    - Play YouTube videos by voice
    - System info: CPU, RAM, disk, battery
    - Date, time, and volume control
    - Top 5 live news headlines (India)
    - AI answers via Groq LLM (llama models)
    - Live web search via DuckDuckGo

============================================================
  WHAT YOU NEED BEFORE STARTING
============================================================

  - Windows 10 or 11
  - Python 3.9 or higher
  - A working microphone
  - Internet connection (for Groq API, speech recognition,
    NewsAPI, YouTube, and web search)

  You will need two free API keys:
    - Groq API key   →  https://console.groq.com
    - NewsAPI key    →  https://newsapi.org

============================================================
  STEP-BY-STEP SETUP GUIDE
============================================================

------------------------------------------------------------
STEP 1 — Install Python
------------------------------------------------------------

  1. Download Python 3.9 or higher from:
       https://www.python.org/downloads/

  2. Run the installer.

  3. IMPORTANT: On the first screen, check the box:
         "Add python.exe to PATH"
     Do this BEFORE clicking Install Now.

  4. Click "Install Now" and wait to finish.

  To verify:
    - Open Command Prompt (Win + R → type cmd → Enter)
    - Type:   python --version
    - You should see something like:  Python 3.11.x

------------------------------------------------------------
STEP 2 — Open the project folder in Command Prompt
------------------------------------------------------------

  1. Open Command Prompt.

  2. Navigate to the folder where beast.py is saved:
       cd C:\Users\YourName\Downloads\beast-assistant

------------------------------------------------------------
STEP 3 — Create a virtual environment (recommended)
------------------------------------------------------------

  Run these two commands one by one:

    python -m venv venv
    venv\Scripts\activate

  You will see (venv) appear at the start of the prompt.
  This keeps the project packages separate from your system.

------------------------------------------------------------
STEP 4 — Install required packages
------------------------------------------------------------

  Run this command:

    pip install openai SpeechRecognition pyttsx3 pywhatkit pyautogui psutil requests beautifulsoup4 duckduckgo-search

  Then install PyAudio (needed for microphone access):

    pip install pyaudio

  If PyAudio fails to install:
    1. Visit:  https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
    2. Download the .whl file matching your Python version
       Example:  PyAudio-0.2.14-cp311-cp311-win_amd64.whl
    3. Install it:
         pip install PyAudio-0.2.14-cp311-cp311-win_amd64.whl

------------------------------------------------------------
STEP 5 — Get your Groq API key
------------------------------------------------------------

  1. Go to:  https://console.groq.com
  2. Sign up for a free account.
  3. Create a new API key from the dashboard.
  4. Open beast.py in Notepad or any text editor.
  5. Find this section near the top:

       client = OpenAI(
           api_key="",    <-- paste your key here
           base_url="https://api.groq.com/openai/v1"
       )

  6. Paste your key inside the quotes and save the file.

------------------------------------------------------------
STEP 6 — Get your NewsAPI key
------------------------------------------------------------

  1. Go to:  https://newsapi.org
  2. Register for a free account.
  3. Copy your API key from the dashboard.
  4. Open beast.py and find the get_latest_news() function.
  5. Replace the key:

       api_key = "YOUR_NEWSAPI_KEY_HERE"

  6. Save the file.

  Note: The free NewsAPI plan allows 100 requests per day.

------------------------------------------------------------
STEP 7 — Set your access password
------------------------------------------------------------

  Beast requires a voice password on startup.
  The default password is:  hello

  To change it, open beast.py and edit this line:

    ASSISTANT_PASSWORD = "hello"

  Replace hello with any word or phrase you want to use.
  Save the file.

------------------------------------------------------------
STEP 8 — Run the assistant
------------------------------------------------------------

  In Command Prompt (with venv active), run:

    python beast.py

  Beast will greet you and ask for your password.
  Speak clearly into your microphone.

  After three wrong attempts, it shuts down automatically.
  Once authenticated, it listens continuously until you
  say:  exit  |  bye  |  quit

============================================================
  VOICE COMMANDS REFERENCE
============================================================

  APPS
    open notepad          Opens Notepad
    open calculator       Opens Calculator
    open paint            Opens Paint
    open cmd              Opens Command Prompt
    open <app name>       Tries to launch app or searches web

  BROWSER & TABS
    search for <query>    Opens Google search in browser
    new tab               Opens a new browser tab
    close tab             Closes the current tab
    next tab              Switches to the next tab
    previous tab          Switches to the previous tab

  MEDIA
    play <song or video>  Plays on YouTube

  SYSTEM INFO
    what time is it       Reads the current time
    today's date          Reads today's date
    battery               Battery level and charge status
    cpu usage             CPU usage percentage and core count
    ram                   RAM total, used, and available
    disk space            Disk total, used, and free space

  VOLUME
    volume up             Increases system volume
    volume down           Decreases system volume
    mute volume           Mutes system volume

  NEWS
    news                  Reads top 5 Indian news headlines

  NAVIGATION
    return / go back      Switches to previous app (Alt+Tab)

  AI & WEB
    ask AI <question>     Answers using Groq LLM only
    <any question>        Searches web and answers via Groq

  EXIT
    exit / bye / quit     Shuts down Beast

============================================================
  HOW IT WORKS
============================================================

  When you speak, Beast runs through this pipeline:

  1. Your voice is captured by the microphone.

  2. Google Speech Recognition converts it to text.

  3. The text is routed:
       - System command?  → Handled locally (time, battery, volume...)
       - Open app?        → Opens via Windows or browser
       - General query?   → Sent to the AI pipeline

  4. AI pipeline:
       - General knowledge question? → Groq LLM answers directly
       - Current or factual query?   → DuckDuckGo fetches live
                                       web data → Groq LLM
                                       summarizes it

  5. The answer is spoken back using pyttsx3 (offline TTS).

  AI Models (tried in order, fastest first):
    1. llama-3.1-8b-instant
    2. llama-3.3-70b-versatile
    3. meta-llama/llama-4-scout-17b-16e-instruct

  Conversation memory: last 10 turns kept per session.
  Memory resets when you restart the script.

============================================================
  TROUBLESHOOTING
============================================================

  "No module named pyaudio"
    → Install manually using the .whl method in Step 4.

  Microphone not detected
    → Go to Windows Settings → Sound → Input
    → Make sure your microphone is set as the default device.

  "Authorization failed" on startup
    → Speak clearly in a quiet room.
    → Make sure you say the exact password word.

  "No command detected" repeatedly
    → Google STT needs an internet connection.
    → Check your network and try again.

  Groq API not responding
    → Verify your API key in beast.py.
    → Check your usage at https://console.groq.com.

  News not loading
    → Your NewsAPI free key allows 100 requests/day.
    → If exceeded, wait until the next day.

  YouTube not playing
    → pywhatkit opens YouTube in your default browser.
    → Make sure a browser is installed and set as default.

  Port / app not opening
    → Run Command Prompt as Administrator and try again.

============================================================
  DEPENDENCIES
============================================================

  openai              Groq API client (OpenAI-compatible)
  SpeechRecognition   Microphone input and Google STT
  pyttsx3             Offline text-to-speech output
  pyaudio             Microphone hardware access
  pywhatkit           YouTube playback by voice
  pyautogui           Keyboard shortcuts and volume control
  psutil              CPU, RAM, disk, and battery info
  requests            HTTP calls for NewsAPI and web fetch
  beautifulsoup4      Extracts clean text from web pages
  duckduckgo-search   Web search without an API key

============================================================
  PROJECT FILES
============================================================

  beast-assistant\
  |
  +-- beast.py           Main assistant script
  +-- requirements.txt   Python package list
  +-- README.txt         This file

============================================================
  NOTES
============================================================

  - Beast is Windows only. App launching and keyboard
    shortcuts use Windows-specific system calls.

  - Speech recognition uses Google's online STT service.
    An internet connection is required for listening.

  - The Groq API is free up to generous rate limits
    for personal and hobby use.

  - All conversation history is stored in memory only
    and is lost when the script is closed.

============================================================
  Beast Voice Assistant | v1.0
  Python 3.9+  |  Groq LLM  |  Google STT  |  pyttsx3
============================================================
