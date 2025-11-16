import speech_recognition as speech_recog
from random import choice, randint
import time
def speech():
    mic = speech_recog.Microphone()
    recog = speech_recog.Recognizer()
    with mic as audio_file:
        recog.adjust_for_ambient_noise(audio_file)
        audio = recog.listen(audio_file)
        return recog.recognize_google(audio, language="pl-PL")
    

levels = {

"easy": ["agenda", "ami", "souris"],
"medium": ["ordinateur", "algorithme", "développeur"],
"hard": ["réseau neuronal", "apprentissage automatique", "intelligence artificielle"]
}

def play_game(level):
    words = levels.get(level, [])
    if not words:
        print("nieprawidlowy poziom trudnosci")
        return
    
    score = 0
    num_attempts = 3
    for _ in range(len(words)):
        random_word = choice(words)
        print(f"prosze powiedziec to slowo: {random_word}")
        recog_word = speech()
        print(recog_word)
        if recog_word == random_word:
            print("dobrze!")
            score += 1
        else:
            print(f"cos jest nie tak. slowo to: {random_word}")
        
        time.sleep(2)
    print(f"koniec gry! twoj wynik to: {score}/{len(words)}")

# selected_level = input("Wybierz poziom trudności (easy/medium/hard): ").lower()
# play_game(selected_level)