time = input("how many minutes the video is? ")
speed = input("what is the speed of the video? ")

#speed of the video
if speed == "1":
    print(f"{time} at the speed of {speed}x is {time} minutes.")
if speed == "1.5":
    print(f"{time} at the speed of {speed}x is {float(time)/1.5} minutes.")
if speed == "2":
    print(f"{time} at the speed of {speed}x is {float(time)/2} minutes.")