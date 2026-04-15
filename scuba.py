import speech_recognition as sr
import os 

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Tô ouvindo...")

    while True:
        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio, language="pt-BR")
            print("Você disse:", text)

            if text == "scuba" :
                os.system("mpv scubaVideo.mp4")
            if text == "parar" :
                break
        except sr.UnknownValueError:
            pass

