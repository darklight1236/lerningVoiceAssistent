import speech_recognition as sr

r = sr.Recognizer()
m = sr.Microphone()

languages = [
    "ru-RU",
    "en-US"
]

for lang in languages:
    try:
        while True:
            print("Say something!")
            with m as source: audio = r.listen(source)
            print("Got it! Now to recognize it...")
            try:
                value = r.recognize_google(audio, language=lang)
                print(f"You said {format(value)}")
            except sr.UnknownValueError:
                print("Oops! Didn't catch that")
            except sr.RequestError as e:
                print("Uh oh! Couldn't request results from Google Speech Recognition service; {0}".format(e))
    except KeyboardInterrupt:
        pass
