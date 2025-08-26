from matplotlib import pyplot as plt
import matplotlib

a = [11,17,16,11,12,11,12,6,6,7,8,9,12,15,14,17,18,21,16,17,20,14,15,15,15,19,21,22,22,22,23]
b = [26,26,28,19,21,17,16,19,18,20,19,22,23,17,20,21,20,22,15,11,15,5,13,17,10,11,13,12,13,6]
x = range(1,32)


plt.figure(figsize=(20,10),dpi=80)

a_x = range(1,len(a)+1)
b_x = range(len(a)+1,len(a)+len(b)+1)

plt.scatter(a_x,a,label = "Mar")
plt.scatter(b_x,b,label = "Oct")

plt.yticks([i for i in range(1,40,2)])

_x = list(a_x)+list(b_x)
_xticks_lable = ["Mar{}".format(i) for i in range(1,len(a)+1)]
_xticks_lable += ["Oct{}".format(i) for i in range(1,len(b)+1)]

plt.xticks(_x[::2],_xticks_lable[::2],rotation = 90)


plt.legend()
plt.title("Temp Comparison")
plt.xlabel("Date")
plt.ylabel("Temp")
plt.grid()


plt.show()