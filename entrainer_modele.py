import pandas as pd, joblib, sys
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from hosts_config import HOSTS

host_key = sys.argv[1]
features = [f[0] for f in HOSTS[host_key]["items"].values()]
df = pd.read_csv(f"dataset_final_{host_key}.csv", index_col="datetime", parse_dates=True)
X = df[features]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
model = IsolationForest(n_estimators=200, contamination=0.05, random_state=42)
model.fit(X_scaled)
nb = (model.predict(X_scaled) == -1).sum()
print(f"{host_key}: {nb} anomalies / {len(df)} ({nb/len(df)*100:.1f}%)")
joblib.dump(model, f"modele_isolation_forest_{host_key}.pkl")
joblib.dump(scaler, f"scaler_{host_key}.pkl")