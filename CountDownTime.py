import time, os, platform

def clear_terminal():
    current_OS =  platform.system()
    if current_OS == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def counter(seconds):
    for x in reversed(range(0, seconds)): # Or for x in range(seconds, 0, -1)
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600) % 24
        days = int(x / 86400)
        if days == hours == minutes == seconds == 0:
            print("TIME'S UP !!")
        else:
            print("**** TIME LEFT! ****")
            print(f"{days}:{hours:02}:{minutes:02}:{seconds:02}")
            time.sleep(1)
            clear_terminal()
            
count_down_time = int(input("Enter count down time in seconds: "))

counter(seconds=count_down_time)
