from gtts import gTTS
import os
while True:
    try:
        text=input("enter text:")
        tts=gTTS(text=text,lang="ar")
        tts.save("text.mp3")
        os.system("start text.mp3")
    except KeyboardInterrupt:
        print("exit")


