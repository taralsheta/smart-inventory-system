import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
import joblib

class DemandForecaster:
    def __init__(self):
        self.model = XGBRegressor(n_estimators=1000, learning_rate=0.05)

    def prepare_features(self, df):
        df['date'] = pd.to_datetime(df['date'])
        df['day_of_week'] = df['date'].dt.dayofweek
        df['month'] = df['date'].dt.month
        df['day'] = df['date'].dt.day
        return df

    def train(self, csv_path):
        df = pd.read_csv(csv_path)
        df = self.prepare_features(df)
        
        # We target 'sales'
        X = df[['day_of_week', 'month', 'day']]
        y = df['sales']
        
        self.model.fit(X, y)
        joblib.dump(self.model, 'models/demand_model.pkl')
        return "Model trained and saved."

    def predict_next_7_days(self):
        model = joblib.load('models/demand_model.pkl')
        # Create next 7 days features
        future_dates = [datetime.now() + timedelta(days=i) for i in range(1, 8)]
        future_df = pd.DataFrame({'date': future_dates})
        future_df = self.prepare_features(future_df)
        
        preds = model.predict(future_df[['day_of_week', 'month', 'day']])
        return dict(zip([d.strftime('%Y-%m-%d') for d in future_dates], preds.tolist()))