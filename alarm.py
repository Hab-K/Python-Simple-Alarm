#     ---------  **** Developing an Alarm

import pygame
import time
import datetime


print()
sound = "alarm.mp3"

def start_Alarm():
    print ("Wake up bruh! ")
    pygame.mixer.init()
    pygame.mixer.music.load(sound)
    pygame.mixer.music.play()
    
    print ("wake up please!")
    pygame.mixer.music.set_volume (200)

    pygame.mixer.music.pause()
    
    time.sleep(3)
    pygame.mixer.music.unpause ()
    print ("wake uppppp!")
# runs for a minute
    for i in range(60):
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play()
        if i%5 == 0:
            print (i)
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
