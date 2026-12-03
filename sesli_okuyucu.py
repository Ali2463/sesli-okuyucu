import pyttsx3

motor = pyttsx3.init()

metin = input("okumasını istediğiniz metni yaz: ")

motor.say(metin)
motor.runAndWait()

print("okuma tamam")
