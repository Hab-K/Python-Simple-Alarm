#     ---------  **** Developing an Alarm

import pygame
import time
import datetime


print()
sound = "_ ዝቅ ብዬ ላመስግነው_ ዘማሪ ዲያቆን አቤል መክብብ _-mahtot(MP3_160K).mp3"

def start_Alarm():
    print ("Wake up bruh! ")
    pygame.mixer.init()
    pygame.mixer.music.load(sound)
    pygame.mixer.music.play()
    for i in range(10):
        print(i)
        time.sleep(1)
    print ("wake up please!")
    pygame.mixer.music.set_volume (200)

    pygame.mixer.music.pause()
    for i in range(5):
        print(i)
        time.sleep(1)
    pygame.mixer.music.unpause ()
# runs for three minutes
    for i in range(180):
        print(i)
        time.sleep(1)
    pygame.mixer.music.stop()
    print("I hope you have already woken up!")

    while pygame.mixer.music.get_busy():
        time.sleep(1)
    
        pygame.mixer.music.pause()
        time.sleep (5)
        pygame.mixer.music.unpause ()

def alarm (Alarm_time):
    t_n_passed = True    
        
    while t_n_passed:
        if datetime.datetime.now().strftime("%H-%M-%S") > Alarm_time:
            print ("The alarm time has already passed, Enter a valid one!!!")
            t_n_passed = False
        else:
            current_time = datetime.datetime.now().strftime("%H-%M-%S")
            

            if current_time == Alarm_time:
                start_Alarm()
                t_n_passed = False

if __name__ == "__main__":
    
    ala_time = input ("Enter the alarm time:(\"HH-MM-SS\"): ")
    
    alarm(ala_time)
