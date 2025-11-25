from whisper_stt import listen
from tts import speak
from intent_handler import BankSystem

bank = BankSystem()

speak("Voice banking assistant activated. How can I assist you?")

while True:
    text = listen()

    if text in ["exit", "quit", "stop", "shutdown"]:
        speak("Shutting down. Goodbye.")
        break

    response = bank.process(text)
    speak(response)
