import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()
    
    

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)



def sing_song():
    lyrics = [
        ("Do you ever feel the need to get away from me?", 0.15),
        ("Do i bore you?", 0.15),
        ("Or do you want to take me from this crowded place to", 0.09,),
        ("Somewhere we can find some peace", 0.10),
        ("And the world is", 0.10),
        ("OURS TO KEEP~~~~", 0.10),
        ("\n""In this world, we are fading away", 0.10),
        ("And im not fine", 0.10),
        ("Sometimes, it gets so lonely", 0.10),
        ("But I'm still scared to ask for help", 0.09),
    ]
    delays = [0.03, 0.8, 9.0, 15.0, 18.0, 20.0, 32.0, 35.0, 36.0, 37.0]
    
    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()