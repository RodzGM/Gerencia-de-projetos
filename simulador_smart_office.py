
import pandas as pd
import numpy as np
import datetime

# Configurações da simulação
start_date = datetime.datetime(2025, 9, 1, 0, 0, 0)
end_date = start_date + datetime.timedelta(days=7)
time_range = pd.date_range(start=start_date, end=end_date, freq="15min")

# IDs de sensores
sensor_ids = {
    "temperature": "temp_01",
    "luminosity": "lux_01",
    "occupancy": "occ_01"
}

# Funções de simulação
def simulate_temperature(ts):
    hour = ts.hour
    if 0 <= hour < 6:
        return np.random.normal(20, 1)
    elif 6 <= hour < 12:
        return np.random.normal(23, 1.5)
    elif 12 <= hour < 18:
        return np.random.normal(25, 1.5)
    else:
        return np.random.normal(22, 1)

def simulate_luminosity(ts):
    hour = ts.hour
    if 6 <= hour < 18:
        return np.random.normal(300, 50)
    else:
        return 0

def simulate_occupancy(ts):
    hour = ts.hour
    weekday = ts.weekday()
    if weekday < 5 and 8 <= hour < 18:
        return np.random.choice([0, 1], p=[0.3, 0.7])
    else:
        return np.random.choice([0, 1], p=[0.8, 0.2])

# Construir dataset
data = []
for ts in time_range:
    data.append([ts, sensor_ids["temperature"], simulate_temperature(ts)])
    data.append([ts, sensor_ids["luminosity"], simulate_luminosity(ts)])
    data.append([ts, sensor_ids["occupancy"], simulate_occupancy(ts)])

df = pd.DataFrame(data, columns=["timestamp", "sensor_id", "value"])

# Salvar em CSV
df.to_csv("smart_office_data.csv", index=False)
print("Arquivo smart_office_data.csv gerado com sucesso!")
