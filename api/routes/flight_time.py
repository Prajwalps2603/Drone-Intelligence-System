from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class FlightTimeRequest(BaseModel):
    battery_capacity: float  # in mAh
    drone_weight: float  # in kg
    payload_weight: float  # in kg
    weather: str = "calm"  # calm, windy, rainy

@router.post("/calculate/flight-time")
def calculate_flight_time(request: FlightTimeRequest):
    weather_multipliers = {
        "calm": 1.0,
        "windy": 0.85,
        "rainy": 0.7
    }
    
    weather_multiplier = weather_multipliers.get(request.weather, 1.0)
    total_weight = request.drone_weight + request.payload_weight
    
    if total_weight > 0 and request.battery_capacity > 0:
        estimated_time = ((request.battery_capacity / (total_weight * 0.15)) * weather_multiplier)
    else:
        estimated_time = 0
    
    range_km = estimated_time * 45 / 60  # convert to hours
    
    if request.drone_weight > 0:
        payload_ratio = (request.payload_weight / request.drone_weight) * 100
        if payload_ratio <= 20:
            recommendation = "Great! Your payload is within optimal range."
        else:
            recommendation = "Keep payload under 20% of drone weight for optimal endurance."
    else:
        recommendation = "Enter drone weight and payload to get recommendations."

    return {
        "estimated_flight_time_minutes": round(estimated_time, 1),
        "estimated_range_km": round(range_km, 1),
        "total_weight_kg": round(total_weight, 1),
        "recommendation": recommendation
    }
