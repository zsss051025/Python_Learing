from matplotlib import pyplot as plt
import matplotlib,random
matplotlib.use('TkAgg')

x = range(0,120)
y = [random.randint(20,35)for i in range(120)]
plt.figure(figsize=(20,10),dpi=80)
plt.plot(x,y)

_xticks_lable = ["10H{}min".format(i) for i in range(60)]
_xticks_lable += ["11H{}min".format(i) for i in range(60)]
plt.xticks(list(x)[::3],_xticks_lable[::3],rotation =50)


plt.xlabel("Time")
plt.ylabel("Temp (℃)")
plt.title("Changment of Temp of 10 to 11 ")

plt.show()
