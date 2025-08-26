from matplotlib import pyplot as plt
import matplotlib,random
matplotlib.use('TkAgg')

y_1 = [1,0,1,1,2,4,3,2,3,4,4,5,6,5,4,3,3,1,1,1]
y_2 = [1,0,3,1,2,2,3,3,2,1,2,1,1,1,1,1,1,1,1,1]
x = list(range(11,31))
plt.figure(figsize=(20,10),dpi=80)
plt.plot(x,y_1,label = "Mine",)
plt.plot(x,y_2,label = "Yours")

_xticks_lable = ["{}years old".format(i) for i in x]
plt.xticks(x,_xticks_lable,rotation = 50)
plt.yticks(range(0,9))

plt.xlabel("Years")
plt.ylabel("Num")


plt.grid(alpha = 0.4)

plt.legend()

plt.show()
