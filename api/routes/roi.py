from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ROIRequest(BaseModel):
    initial_investment: float
    monthly_cost: float
    monthly_revenue: float

@router.post("/calculate/roi")
def calculate_roi(request: ROIRequest):
    monthly_profit = request.monthly_revenue - request.monthly_cost
    yearly_profit = monthly_profit * 12

    if monthly_profit <= 0 or request.initial_investment <= 0:
        return {
            "monthly_profit": monthly_profit,
            "yearly_profit": yearly_profit,
            "roi_percentage": 0.0,
            "break_even_months": "∞",
            "recommendation": "Review operational costs to improve profitability."
        }

    roi_percentage = ((yearly_profit - request.initial_investment) / request.initial_investment) * 100
    break_even_months = request.initial_investment / monthly_profit

    recommendation = (
        "Profitable operations with positive monthly cash flow." 
        if monthly_profit > 0 
        else "Review operational costs to improve profitability."
    )

    return {
        "monthly_profit": round(monthly_profit, 2),
        "yearly_profit": round(yearly_profit, 2),
        "roi_percentage": round(roi_percentage, 1),
        "break_even_months": round(break_even_months, 1),
        "recommendation": recommendation
    }
