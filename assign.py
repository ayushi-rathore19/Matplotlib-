import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. CREATE A CSV FILE
# -----------------------------
data = {
    "day": [1, 2, 3, 4, 5, 6, 7],
    "study_hours": [2, 3, 4, 5, 3, 2, 4],
    "sleep_hours": [6, 7, 8, 7, 9, 8, 6],
    "coding_hours": [5, 6, 6, 7, 5, 4, 3]
}

df = pd.DataFrame(data)
df.to_csv("daily_activity.csv", index=False)

print("CSV file created successfully!")


# -----------------------------
# 2. READ THE CSV USING PANDAS
# -----------------------------
df_read = pd.read_csv("daily_activity.csv")
print(df_read)


# -----------------------------
# 3. PLOT THE DATA OVER TIME
# -----------------------------
plt.figure(figsize=(10,5))

plt.plot(df_read["day"], df_read["study_hours"], label="Study Hours")
plt.plot(df_read["day"], df_read["sleep_hours"], label="Sleep Hours")
plt.plot(df_read["day"], df_read["coding_hours"], label="Coding Hours")

plt.xlabel("Day")
plt.ylabel("Hours")
plt.title("Daily Activity Tracking Over Time")
plt.legend()
plt.grid(True)
plt.show()