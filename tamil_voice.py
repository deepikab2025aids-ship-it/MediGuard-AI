from gtts import gTTS
from playsound import playsound
import os
import time


def speak_tamil(text):

    file = "tamil_voice_new.mp3"


    if os.path.exists(file):

        os.remove(file)


    tts = gTTS(
        text=text,
        lang="ta"
    )


    tts.save(file)


    time.sleep(1)


    playsound(file)