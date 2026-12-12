import requests as r
import pandas as pd
import os

def getweeklyupdate(start_date,end_date):
    url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    request=r.get(url,timeout=10)
    request.raise_for_status()
    data=request.json()
    return data

def getmintemp(data):
    return data['daily']['temperature_2m_min']

def getmaxtemp(data):
    return data['daily']['temperature_2m_max']

def getdates(data):
    return data['daily']['time']

def dataframe(data):
    weatherdata={
       "Dates":getdates(data),
        "Maximum Temperature":getmintemp(data),
        "Minimum Temperature":getmaxtemp(data)
    }
    df=pd.DataFrame(weatherdata)
    return df


def savefile(df):
    filename="weather.xlsx"
    if os.path.exists(filename):
        print("file is already created, append values")
        df.to_excel(filename,index=False)

    else:
        print("file doesn,t exist")
        df.to_csv(filename,index=False)

    print("Data Successfully")
    