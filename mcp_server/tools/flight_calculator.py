"""
Flight Time Calculator Tool
Calculates estimated flight time, range, and provides recommendations
"""

def calculate_flight_time(battery_capacity: float, drone_weight: float, payload_weight: float, weather: str = "calm") -> dict:
    """
    Calculate flight time based on drone specifications and weather
    
    Args:
        battery_capacity: Battery capacity in mAh
        drone_weight: Drone weight in kg
        payload_weight: Payload weight in kg
        weather: Weather conditions (calm, windy, rainy)
    
    Returns:
        Dictionary with flight time, range, and recommendations
    """
    
    weather_multipliers = {
        "calm": 1.0,
        "windy": 0.85,  # 15% reduction
        "rainy": 0.70   # 30% reduction
    }
    
    weather_multiplier = weather_multipliers.get(weather.lower(), 1.0)
    total_weight = drone_weight + payload_weight
    
    if total_weight > 0 and battery_capacity > 0:
        base_flight_time = (battery_capacity / 1000) / (total_weight * 0.15)  # Convert mAh to Ah
        estimated_flight_time = base_flight_time * weather_multiplier
    else:
        estimated_flight_time = 0
    
    estimated_range = (estimated_flight_time / 60) * 45  # Convert minutes to hours
    
    safe_flight_time = estimated_flight_time * 0.8
    safe_range = estimated_range * 0.8
    
    recommendations = []
    
    if drone_weight > 0:
        payload_ratio = (payload_weight / drone_weight) * 100
        if payload_ratio > 25:
            recommendations.append("⚠️ High payload ratio (>25%). Consider reducing payload for better endurance.")
        elif payload_ratio > 20:
            recommendations.append("⚠️ Moderate payload ratio (20-25%). Flight time may be reduced.")
        else:
            recommendations.append("✓ Good payload ratio (<20%). Optimal for endurance.")
    
    if weather.lower() == "windy":
        recommendations.append("⚠️ Windy conditions detected. Reduce flight time by 15% and fly at lower altitudes.")
    elif weather.lower() == "rainy":
        recommendations.append("❗ Rainy conditions. Flight not recommended unless drone is weather-resistant. Reduce time by 30%.")
    else:
        recommendations.append("✓ Calm weather conditions. Optimal for flying.")
    
    if battery_capacity < 3000:
        recommendations.append("💡 Consider upgrading to a higher capacity battery (>5000mAh) for longer flights.")
    
    recommendations.append("🔋 Always land with at least 20% battery remaining for safety.")
    recommendations.append("📍 Plan your route to stay within safe range limits.")
    
    return {
        "estimated_flight_time_minutes": round(estimated_flight_time, 1),
        "safe_flight_time_minutes": round(safe_flight_time, 1),
        "estimated_range_km": round(estimated_range, 1),
        "safe_range_km": round(safe_range, 1),
        "total_weight_kg": round(total_weight, 2),
        "weather_condition": weather,
        "weather_impact_percentage": int((1 - weather_multiplier) * 100),
        "payload_ratio_percentage": round((payload_weight / drone_weight * 100), 1) if drone_weight > 0 else 0,
        "recommendations": recommendations,
        "battery_specs": {
            "capacity_mah": battery_capacity,
            "estimated_consumption_ah_per_minute": round(total_weight * 0.15, 3)
        }
    }
