import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("jobs_data.csv")

skill_counts = df["Skill"].value_counts()

print(skill_counts)

skill_counts.plot(kind="bar")
plt.title("Most Demanded Skills")
plt.xlabel("Skills")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("skill_frequency.png")

plt.show()