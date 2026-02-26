import pyttsx3
import speech_recognition as Sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib

engine=pyttsx3.init('sapi5')
voices=engine.getProperty('voices')
engine.setProperty('voices',voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()
      
def wishMe():
    hour=int (datetime.datetime.now().hour) 
    if hour>=0 and hour <12 :
        speak ("GOOD MORNING")
        
    elif hour>=12 and hour <18:
        speak("GOOD AFTERNOON")
        
    else:
        ("GOOD EVENING")
    speak("I AM JARVIS SIR. PLEASE TELL ME HOW CAN I HELP YOU")
        
def takeCommand():
    r=Sr.Recognizer()
    with Sr.Microphone() as source:
        print("Listening")
        r.pause_threshold=1
        audio=r.listen(source)
        
    try:
        print("Recognising....")  
        query=r.recognize_google(audio,language='en-in')
        print("user said:{query}\n")
        
    except Exception as e:
        print("say that again please.")
        return "Name"
    return query
def sendEmail(to,content):
    server = smtplib.SMTP('smtp.gamil.com',587)
    server.ehlo()
    server.starttls()
    server.login('rjha19451@gmail.com','anshgt12C')
    server.Sendmail('rjha19451@gmail.com',to ,content)
    server.close()
    
if __name__ := "__main__":
        wishMe()
        while True:
            query=takeCommand().lower()
            
            if'wikipedia' in query:
                speak('Searching  wikipedia')
                query=query.replace("wikipedia", "")
                results=wikipedia.summary(query,sentences=10)
                speak('According to wikipedia')
                print(results)
                speak(results)
                
            elif 'open youtube' in query:
                webbrowser.open  ("youtube.com")
                
            elif'open google' in query:
                webbrowser.open("google.com")
                
            elif'open stackoverflow'in query:
                webbrowser.open("stackoverflow.com")
                
            elif'play music'in query:
                music_dir=r'C:\fav music'                 
                songs=os.listdir(music_dir)
                
                print (songs)
                os.startfile(os.path.join(music_dir,songs[0]))
                
            elif'the time' in query:
                StrTime= datetime.datetime.now().strftime("%H%m%S") 
                speak(f"sir, the time is {StrTime}")
                
            elif'open code' in query:
                Codepath= r"C:\Users\anshg\OneDrive\Desktop\Visual Studio Code.lnk"
                os.startfile(Codepath)
                
            elif'email to ansh' in query:
                try:
                    speak("what would i say ?")
                    content= takeCommand()
                    to="ANSHrjha19451@gmail.com"
                    sendEmail(to,content)
                    speak("email has been sent !")
                except Exception as e:
                    print(e)
                    speak("sorry my friend/Sir. I am not able to send this email")
                else:
                    print("No query amtched") 