import pandas as pd
from datetime import datetime

# 1. String to Datetime conversion
date_str = "2026-04-15 14:30:00"
date_obj = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")

print(f"Standard Object: {date_obj}")
print(f"Type: {type(date_obj)}")

# 2. Creating a DataFrame
data = {
    "date": ["2026-01-10", "2026-02-15", "2026-03-20"]
}

df = pd.DataFrame(data)

# 3. Converting column to datetime
df["date"] = pd.to_datetime(df["date"])

# 4. Extracting features using .dt
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
# 'day_name' is already English by default
df["day_name"] = df["date"].dt.day_name() 

print("\n--- Full DataFrame ---")
print(df)

# 5. Filtering (Filtering for February)
filtered_df = df[df["month"] == 2]

print("\n--- Filtered Data (February) ---")
print(filtered_df)