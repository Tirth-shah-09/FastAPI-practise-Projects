
from fastapi.responses import JSONResponse
from fastapi import FastAPI
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse
from config.city_tier import tier_1_cities,tier_2_cities
from model.predict import predict_output,model,MODEL_VERSION
import pandas as pd
app=FastAPI()
#MLFlow 




@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    input_df=pd.DataFrame([{
        'bmi':data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.lifestyle_risk,
        'city_tier':data.city_tier,
        'income_lpa':data.income_lpa,
        'occupation':data.occupation
    }])
    try:
        prediction=predict_output(input_df)
        return JSONResponse(status_code=200,content={'predicted_category':prediction})
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))

@app.get('/')
def home():
    return {'message':'Home page for the APIs'}

#for machine readability(cloud servers like AWS)    
@app.get('/health')
def home():
    return {
        'status':'OK',
        'version':MODEL_VERSION,
        'model_loaded':model is not None
        }