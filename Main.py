import matplotlib.pyplot as plt
import numpy as np
data={
    "Japanese":87,
    "French":90,
    "Spanish":78,
    "Hindi":85,
    "Sanskrit":80
}
subject=list(data.keys())
scores=list(data.values())
fig=plt.subplots(figsize=(10,5))
plt.bar(subject,scores,color="yellow",width=0.4)
plt.title("Bar graph of scores")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.legend()
plt.show()