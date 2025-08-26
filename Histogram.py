from matplotlib import pyplot as plt
import matplotlib

a = ["War for the Planet of the Apes", "Dunkirk", "Spider-Man: Homecoming", "Wolf Warrior 2"] 
b_16 = [15746, 312, 4497, 319]
b_15 = [12357, 156, 2045, 168]
b_14 = [2358, 399, 2358, 382]

width = 0.2

x_14 = list(range(len(a)))
x_15 = [i+width for i in x_14]
x_16 = [i+width*2 for i in x_14]

plt.figure(figsize=(20,10),dpi=80)
plt.bar(range(len(a)),b_14,width=0.2)
plt.bar(x_15,b_15,width=0.2)
plt.bar(x_16,b_16,width=0.2)

plt.show()



