const API_BASE_URL = 'http://localhost:8000';


async function fetchWithTimeout(url, options = {}, timeout = 5000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal
    });
    clearTimeout(timeoutId);
    return response;
  } catch (error) {
    clearTimeout(timeoutId);
    throw error;
  }
}


export async function calculateFlightTime(params) {
  try {
    const response = await fetchWithTimeout(
      `${API_BASE_URL}/calculate/flight-time`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          battery_capacity: parseFloat(params.batteryCapacity) || 0,
          drone_weight: parseFloat(params.droneWeight) || 0,
          payload_weight: parseFloat(params.payload) || 0,
          weather: params.weather || 'calm'
        })
      },
      5000 // 5 second timeout
    );
    
    if (!response.ok) {
      console.warn(`Flight time calculation failed: ${response.status}`);
      throw new Error(`API error: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('Error calculating flight time:', error);
    
    const batteryCapacity = parseFloat(params.batteryCapacity) || 0;
    const droneWeight = parseFloat(params.droneWeight) || 0;
    const payload = parseFloat(params.payload) || 0;
    const totalWeight = droneWeight + payload;
    
    const weatherMultipliers = { calm: 1.0, windy: 0.85, rainy: 0.7 };
    const weatherMultiplier = weatherMultipliers[params.weather] || 1.0;
    
    let estimatedTime = 0;
    if (totalWeight > 0 && batteryCapacity > 0) {
      estimatedTime = ((batteryCapacity / (totalWeight * 0.15)) * weatherMultiplier);
    }
    
    const rangeKm = estimatedTime * 45 / 60;
    
    let recommendation = 'Enter values to get recommendations.';
    if (droneWeight > 0 && payload > 0) {
      const payloadRatio = (payload / droneWeight) * 100;
      recommendation = payloadRatio <= 20 
        ? 'Great! Your payload is within optimal range.' 
        : 'Keep payload under 20% of drone weight for optimal endurance.';
    }
    
    return {
      estimated_flight_time_minutes: Math.round(estimatedTime * 10) / 10,
      estimated_range_km: Math.round(rangeKm * 10) / 10,
      total_weight_kg: Math.round(totalWeight * 10) / 10,
      recommendation: recommendation
    };
  }
}


export async function calculateROI(params) {
  try {
    const response = await fetchWithTimeout(
      `${API_BASE_URL}/calculate/roi`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          initial_investment: parseFloat(params.initialInvestment) || 0,
          monthly_cost: parseFloat(params.operationalCost) || 0,
          monthly_revenue: parseFloat(params.revenue) || 0
        })
      },
      5000 // 5 second timeout
    );
    
    if (!response.ok) {
      console.warn(`ROI calculation failed: ${response.status}`);
      throw new Error(`API error: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('Error calculating ROI:', error);
    
    const revenue = parseFloat(params.revenue) || 0;
    const operationalCost = parseFloat(params.operationalCost) || 0;
    const initialInvestment = parseFloat(params.initialInvestment) || 0;
    
    const monthlyProfit = revenue - operationalCost;
    const yearlyProfit = monthlyProfit * 12;
    
    let roiPercentage = 0;
    let breakEvenMonths = '∞';
    
    if (initialInvestment > 0) {
      roiPercentage = ((yearlyProfit / initialInvestment) * 100);
      if (monthlyProfit > 0) {
        breakEvenMonths = Math.ceil(initialInvestment / monthlyProfit).toString();
      }
    }
    
    let recommendation = 'Enter values to calculate ROI.';
    if (revenue > 0 && operationalCost > 0) {
      if (monthlyProfit > 0) {
        recommendation = roiPercentage >= 20 
          ? `Excellent ROI! ${roiPercentage.toFixed(1)}% annual return is very profitable.`
          : `Good ROI. Consider optimizing costs to improve margins.`;
      } else {
        recommendation = 'Warning: Operating at a loss. Revenue is less than operational costs.';
      }
    }
    
    return {
      monthly_profit: monthlyProfit,
      yearly_profit: yearlyProfit,
      roi_percentage: Math.round(roiPercentage * 10) / 10,
      break_even_months: breakEvenMonths,
      recommendation: recommendation
    };
  }
}
