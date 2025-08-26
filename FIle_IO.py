import time
t = time.localtime()
s = time.strftime('%Y-%m-%d-%H-%M-%S',t)
print(s)

filename = f'/home/zssss/Photo/{s}.jpg'

f = open(filename,'wb')
