import pandas as pd

df = pd.read_csv("final_dataset.csv")
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
df.to_csv("final_dataset.csv", index=False)

print("Dataset shuffled.")
