import sounddevice as sd
import whisper
import scipy.io.wavfile as wav

model = whisper.load_model("base")

def listen():
    print("\nListening... Speak now.")

    fs = 16000
    duration = 4  # seconds
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    wav.write("voice.wav", fs, audio)

    result = model.transcribe("voice.wav")
    text = result["text"].strip().lower()

    print("You:", text)
    return text
