from fastapi import FastAPI, HTTPException, Security, Depends
from fastapi.security.api_key import APIKeyHeader
from starlette.status import HTTP_403_FORBIDDEN

app = FastAPI(title="Smart Stock API")

# In a real app, these would be in a database
API_KEY = "sk_live_123456789"
API_KEY_NAME = "access_token"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

async def get_api_key(api_key_header: str = Security(api_key_header)):
    if api_key_header == API_KEY:
        return api_key_header
    else:
        raise HTTPException(
            status_code=HTTP_403_FORBIDDEN, detail="Could not validate credentials"
        )

@app.get("/predict/demand")
def get_prediction(api_key: str = Depends(get_api_key)):
    # Your forecasting logic here
    return {"forecast": "Secure Data Accessed"}

@app.post("/train")
def train_model():
    status = forecaster.train('data/sales_history.csv')
    return {"message": status}