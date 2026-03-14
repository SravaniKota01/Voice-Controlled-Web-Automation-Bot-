import speech_recognition as sr
from selenium import webdriver

class VoiceBot:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.driver = None
        self.listenOnMic()

    def open_browser(self, url):
        if self.driver is None:
            self.driver = webdriver.Chrome()
        self.driver.get(url)

    def listenOnMic(self):
        while True:
            try:
                with sr.Microphone() as source:
                    print("🎤 Listening...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = self.recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=5,
                    )

                command = self.recognizer.recognize_google(audio).lower()
                print("🗣️ You said:", command)

                if "open youtube" in command:
                    print("▶️ Opening YouTube")
                    self.open_browser("https://www.youtube.com")

                elif "open whatsapp" in command:
                    print("💬 Opening WhatsApp Web")
                    self.open_browser("https://web.whatsapp.com")
                elif "open google" in command:
                    print("💬 Opening google web")
                    self.open_browser("https://www.google.com")

                elif "search" in command:
                    query = command.split("search")[-1].strip()
                    print("🔍 Searching:", query)
                    self.open_browser(f"https://www.google.com/search?q={query}")

                elif "stop" in command or "exit" in command:
                    print("👋 Exiting voice bot")
                    break

                else:
                    print("🤔 Command not supported")

            except sr.WaitTimeoutError:
                print("⏱️ No speech detected")

            except sr.UnknownValueError:
                print("❌ Could not understand audio")

            except Exception as e:
                print("⚠️ Error:", e)


bot = VoiceBot()
