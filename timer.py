import time
def timer(minutes):
    seconds = 60 * minutes

    while seconds >= 0:
        min = seconds // 60
        sec = seconds % 60
        seconds-=1
        time.sleep(1)