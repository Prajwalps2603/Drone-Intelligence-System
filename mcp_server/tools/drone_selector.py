"""
Drone Selector Tool
Recommends best drones based on requirements and use case
"""

def select_drone(use_case: str, budget: float, required_flight_time: int, 
                required_range: float, payload_capacity: float, camera_required: bool) -> dict:
    """
    Select and recommend drones based on requirements
    
    Args:
        use_case: Intended use case (agriculture, photography, delivery, etc.)
        budget: Maximum budget in INR
        required_flight_time: Minimum required flight time in minutes
        required_range: Minimum required range in km
        payload_capacity: Required payload capacity in kg
        camera_required: Whether camera is required
    
    Returns:
        Dictionary with top drone recommendations and comparisons
    """
    
    drone_database = [
        {
            "name": "DJI Mavic 3 Pro",
            "price": 189000,
            "flight_time": 43,
            "range": 15,
            "payload": 0.9,
            "camera": "4K Hasselblad (multiple cameras)",
            "weight": 0.895,
            "use_cases": ["photography", "videography", "mapping", "inspection"],
            "pros": ["Excellent camera quality", "Long flight time", "Obstacle avoidance"],
            "cons": ["Expensive", "Limited payload capacity"]
        },
        {
            "name": "DJI Air 3",
            "price": 95000,
            "flight_time": 46,
            "range": 12,
            "payload": 0.7,
            "camera": "Dual 4K camera",
            "weight": 0.720,
            "use_cases": ["photography", "videography", "mapping"],
            "pros": ["Good value", "Long flight time", "Lightweight"],
            "cons": ["Average payload capacity", "Less professional features"]
        },
        {
            "name": "DJI Mini 3 Pro",
            "price": 52000,
            "flight_time": 34,
            "range": 10,
            "payload": 0.249,
            "camera": "4K with 3-axis gimbal",
            "weight": 0.249,
            "use_cases": ["photography", "videography", "hobby"],
            "pros": ["No registration needed (Nano)", "Affordable", "Portable"],
            "cons": ["Very limited payload", "Shorter range"]
        },
        {
            "name": "DJI Agras T40",
            "price": 950000,
            "flight_time": 14,
            "range": 5,
            "payload": 40,
            "camera": "FPV camera",
            "weight": 47,
            "use_cases": ["agriculture", "crop spraying"],
            "pros": ["High payload", "Purpose-built for agriculture", "Government subsidies"],
            "cons": ["Very expensive", "Short flight time", "Specialized use"]
        },
        {
            "name": "ideaForge SWITCH UAV",
            "price": 350000,
            "flight_time": 60,
            "range": 15,
            "payload": 1.5,
            "camera": "HD with thermal imaging",
            "weight": 8.5,
            "use_cases": ["surveillance", "security", "inspection", "defense"],
            "pros": ["Made in India", "Long endurance", "Dual camera system"],
            "cons": ["Expensive", "Requires training"]
        },
        {
            "name": "DJI Matrice 300 RTK",
            "price": 850000,
            "flight_time": 55,
            "range": 15,
            "payload": 2.7,
            "camera": "Multiple payload options",
            "weight": 6.3,
            "use_cases": ["surveying", "mapping", "inspection", "industrial"],
            "pros": ["Professional-grade", "Modular payload", "RTK precision"],
            "cons": ["Very expensive", "Complex operations"]
        },
        {
            "name": "Garuda Aerospace Kisan Drone",
            "price": 485000,
            "flight_time": 18,
            "range": 5,
            "payload": 16,
            "camera": "Basic FPV",
            "weight": 25,
            "use_cases": ["agriculture", "spraying"],
            "pros": ["Made in India", "Government subsidies (50%)", "Agriculture-focused"],
            "cons": ["Limited applications", "Short flight time"]
        },
        {
            "name": "DJI Phantom 4 RTK",
            "price": 450000,
            "flight_time": 30,
            "range": 7,
            "payload": 1.4,
            "camera": "20MP with RTK",
            "weight": 1.391,
            "use_cases": ["surveying", "mapping", "construction"],
            "pros": ["High precision", "Good for mapping", "Reliable"],
            "cons": ["Expensive", "Older model"]
        }
    ]
    
    recommendations = []
    
    for drone in drone_database:
        use_case_match = any(uc in drone["use_cases"] for uc in use_case.lower().split())
        if not use_case_match and use_case.lower() != "general":
            continue
        
        if drone["price"] > budget:
            continue
        if drone["flight_time"] < required_flight_time:
            continue
        if drone["range"] < required_range:
            continue
        if drone["payload"] < payload_capacity:
            continue
        if camera_required and drone["camera"] == "None":
            continue
        
        score = 0
        max_score = 100
        
        price_ratio = drone["price"] / budget if budget > 0 else 1
        if price_ratio <= 0.5:
            score += 30
        elif price_ratio <= 0.7:
            score += 25
        elif price_ratio <= 0.85:
            score += 20
        else:
            score += 15
        
        time_excess = (drone["flight_time"] - required_flight_time) / required_flight_time if required_flight_time > 0 else 0
        if time_excess >= 0.5:
            score += 20
        elif time_excess >= 0.2:
            score += 15
        elif time_excess >= 0:
            score += 10
        
        range_excess = (drone["range"] - required_range) / required_range if required_range > 0 else 0
        if range_excess >= 0.5:
            score += 15
        elif range_excess >= 0.2:
            score += 12
        elif range_excess >= 0:
            score += 8
        
        payload_excess = (drone["payload"] - payload_capacity) / payload_capacity if payload_capacity > 0 else 0
        if payload_excess >= 0.5:
            score += 15
        elif payload_excess >= 0.2:
            score += 12
        elif payload_excess >= 0:
            score += 8
        
        if use_case.lower() in drone["use_cases"]:
            score += 20
        elif use_case_match:
            score += 10
        
        score = min(score, max_score)
        
        recommendations.append({
            "drone": drone,
            "suitability_score": round(score, 1),
            "meets_requirements": True
        })
    
    recommendations.sort(key=lambda x: x["suitability_score"], reverse=True)
    
    top_recommendations = recommendations[:5]
    
    if not top_recommendations:
        alternatives = []
        for drone in drone_database:
            if drone["price"] <= budget * 1.2:  # 20% over budget
                alternatives.append({
                    "drone": drone,
                    "reason": "Slightly over budget but good match",
                    "price_difference": drone["price"] - budget
                })
        
        alternatives.sort(key=lambda x: x["price_difference"])
        alternatives = alternatives[:3]
    else:
        alternatives = []
    
    if top_recommendations:
        best_match = top_recommendations[0]["drone"]
        
        comparison_summary = {
            "best_overall": best_match["name"],
            "best_value": min(top_recommendations, key=lambda x: x["drone"]["price"])["drone"]["name"],
            "longest_flight": max(top_recommendations, key=lambda x: x["drone"]["flight_time"])["drone"]["name"],
            "highest_payload": max(top_recommendations, key=lambda x: x["drone"]["payload"])["drone"]["name"]
        }
    else:
        best_match = None
        comparison_summary = {}
    
    general_recommendations = []
    
    if len(top_recommendations) == 0:
        general_recommendations.append("❗ No drones match all requirements. Consider:")
        general_recommendations.append("   • Increasing budget")
        general_recommendations.append("   • Reducing flight time/range requirements")
        general_recommendations.append("   • Using multiple drones for different tasks")
    elif len(top_recommendations) < 3:
        general_recommendations.append("⚠️ Limited options available. Consider expanding requirements.")
    else:
        general_recommendations.append(f"✓ Found {len(top_recommendations)} suitable drones for your requirements!")
    
    use_case_lower = use_case.lower()
    if "agriculture" in use_case_lower:
        general_recommendations.append("💡 Check government subsidies (up to 50% for agricultural drones)")
        general_recommendations.append("💡 Consider Made-in-India drones for higher subsidy eligibility")
    elif "photography" in use_case_lower or "videography" in use_case_lower:
        general_recommendations.append("💡 Prioritize camera quality and gimbal stabilization")
    elif "delivery" in use_case_lower:
        general_recommendations.append("💡 Ensure BVLOS (Beyond Visual Line of Sight) approval compatibility")
    elif "surveillance" in use_case_lower:
        general_recommendations.append("💡 Consider drones with thermal imaging for 24/7 operations")
    
    if budget < 100000:
        general_recommendations.append("💡 Budget segment: Focus on consumer drones (DJI Mini, Air series)")
    elif budget < 500000:
        general_recommendations.append("💡 Mid-range budget: Professional features available (DJI Mavic, Phantom)")
    else:
        general_recommendations.append("💡 Enterprise budget: Industrial-grade options available")
    
    return {
        "search_criteria": {
            "use_case": use_case,
            "budget_inr": budget,
            "required_flight_time_minutes": required_flight_time,
            "required_range_km": required_range,
            "required_payload_kg": payload_capacity,
            "camera_required": camera_required
        },
        "recommendations": [
            {
                "rank": idx + 1,
                "name": rec["drone"]["name"],
                "price_inr": rec["drone"]["price"],
                "suitability_score": rec["suitability_score"],
                "flight_time_minutes": rec["drone"]["flight_time"],
                "range_km": rec["drone"]["range"],
                "payload_kg": rec["drone"]["payload"],
                "camera": rec["drone"]["camera"],
                "weight_kg": rec["drone"]["weight"],
                "use_cases": rec["drone"]["use_cases"],
                "pros": rec["drone"]["pros"],
                "cons": rec["drone"]["cons"],
                "budget_utilization_percentage": round((rec["drone"]["price"] / budget * 100), 1) if budget > 0 else 0
            }
            for idx, rec in enumerate(top_recommendations)
        ],
        "alternatives": alternatives if not top_recommendations else [],
        "comparison_summary": comparison_summary,
        "general_recommendations": general_recommendations,
        "next_steps": [
            "Compare detailed specifications of top 3 drones",
            "Check availability and warranty in your region",
            "Verify compliance with DGCA regulations",
            "Consider training requirements and operating costs",
            "Read user reviews and seek expert opinions"
        ],
        "total_matches": len(top_recommendations)
    }
