import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_mock_data():
    dates = pd.date_range(start="2024-01-01", periods=500, freq='D')
    products = ['Wireless Sensor', 'Industrial Controller', 'Ethernet Switch']
    data = []

    for prod in products:
        base_demand = np.random.randint(50, 100)
        for date in dates:
            # Simulate seasonality (higher demand on weekends)
            weekend_boost = 1.3 if date.weekday() >= 5 else 1.0
            # Simulate a trend (growing business)
            trend = 1 + (date - dates[0]).days / 1000 
            demand = int(base_demand * weekend_boost * trend + np.random.normal(0, 5))
            data.append([date, prod, max(0, demand)])

    df = pd.DataFrame(data, columns=['date', 'product_name', 'sales'])
    df.to_csv('data/sales_history.csv', index=False)
    print("Dataset created in data/sales_history.csv")

if __name__ == "__main__":
    generate_mock_data()