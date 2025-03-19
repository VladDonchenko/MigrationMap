# -*- coding: utf-8 -*-

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict
from typing import List, Dict, Tuple
import pandas as pd
import numpy as np
from data_processing.migration_analyzer import MigrationAnalyzer
import os
import uvicorn

app = FastAPI(
    title="Migration Map API",
    description="API для анализа и визуализации миграционных потоков между городами",
    version="1.0.0"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение статических файлов
app.mount("/static", StaticFiles(directory="src/api/static"), name="static")

class MigrationData(BaseModel):
    migration_id: str
    city: str
    timestamp: str
    count: int

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "migration_id": "1",
                "city": "Москва",
                "timestamp": "2023-01-01",
                "count": 100
            }
        }
    )

class CityCoordinates(BaseModel):
    city: str
    latitude: float
    longitude: float

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "city": "Москва",
                "latitude": 55.7558,
                "longitude": 37.6173
            }
        }
    )

@app.get("/", response_class=HTMLResponse)
async def root():
    return FileResponse("src/api/static/index.html")

@app.post("/analyze")
async def analyze_migration(
    migration_data: List[MigrationData],
    city_coordinates: List[CityCoordinates]
):
    try:
        # Преобразование данных в DataFrame
        df = pd.DataFrame([m.model_dump() for m in migration_data])
        coords_dict = {c.city: (c.latitude, c.longitude) for c in city_coordinates}
        
        # Анализ данных
        analyzer = MigrationAnalyzer()
        results = analyzer.analyze_migration_flows(df, coords_dict)
        
        # Добавляем статистику по городам
        city_stats = []
        for city in coords_dict.keys():
            city_data = df[df['city'] == city]
            immigration = int(city_data['count'].sum())
            emigration = int(df[df['migration_id'].isin(city_data['migration_id']) & (df['city'] != city)]['count'].sum())
            
            city_stats.append({
                "city": city,
                "latitude": coords_dict[city][0],
                "longitude": coords_dict[city][1],
                "population": 1000000,  # Примерное население
                "immigration": immigration,
                "emigration": emigration
            })
        
        # Добавляем статистику в результаты
        results["city_stats"] = city_stats
        
        # Преобразуем numpy.int64 в обычные int
        for pattern in results.get("patterns", []):
            pattern["support"] = float(pattern["support"])
            pattern["itemsets"] = list(pattern["itemsets"])
        
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    print("Запуск сервера Migration Map API...")
    print("Документация API доступна по адресу: http://localhost:8000/docs")
    print("Интерактивная карта доступна по адресу: http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000) 