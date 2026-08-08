import pandas as pd, sys
host_key = sys.argv[1]
df = pd.read_csv(f"donnees_brutes_{host_key}.csv")
df["datetime"] = pd.to_datetime(df["timestamp"], unit="s")
df_pivot = df.pivot_table(index="datetime", columns="metric", values="value", aggfunc="mean")
df_resampled = df_pivot.resample("5min").mean().interpolate(method="linear").dropna()
df_resampled.to_csv(f"dataset_final_{host_key}.csv")
print(f"{df_resampled.shape[0]} lignes, {df_resampled.shape[1]} colonnes -> dataset_final_{host_key}.csv")