'''
First we will understand how to get speech recongized -> TTS --> gTTS
pip install gTTS
pip install playsound==1.2.2
#Step 1: text to speech and play the audio directly
import gtts
import playsound
from gtts import gTTS #Google Text to speech
text = gTTS("PFS-VSP-007 batch students are good but sometimes lazy")
print(text)
text.save("hello.mp3")
#now we want to change language
text = gTTS("PFS-VSP-OO7 Batch students are good but sometimes lazy",
            lang = 'fr',tld="fr")
#text.save("audio.mp3")
playsound.playsound("audio.mp3")
'''
#Step2:speech to text STT --> speechrecogntion
#pip install speedrecognition
import speech_recognition as sr
#now we will make use of above module to get microphone as source
def speak(text):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Ikaa modaledamaaaa")
        audio = r.listen(source)
    #now we can give out input
    data = ""
    #now we will give our Exception block (try,except)
    try:
        data = r.recognize_google(audio,language="en-US")
        print("You said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you speak louder")
    except sr.requestError as e:
        print("Request Failed")
    return data
listen() #
    
