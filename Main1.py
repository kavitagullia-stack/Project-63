import matplotlib.pyplot as plt
import numpy as np
fig=plt.subplots(figsize=(10,5))
barwidth=0.25
it=[12,10,13,8,32]
Aerospace=[34,25,38,12,15]
tech=[23,34,12,25,32]
bar1=np.arange(len(it))
bar2=[x+barwidth for x in bar1]
bar3=[x+barwidth for x in bar2]
plt.bar(bar1,it,color="red",width=barwidth,edgecolor="grey",label="it")
plt.bar(bar2,Aerospace,color="blue",width=barwidth,edgecolor="grey",label="Aerospace")
plt.bar(bar3,tech,color="green",width=barwidth,edgecolor="grey",label="Technology")
plt.legend()
plt.show()
