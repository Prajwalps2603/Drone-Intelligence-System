"""
ROI Calculator Tool
Calculates ROI, break-even analysis, and profitability metrics
"""

def calculate_roi(use_case: str, initial_investment: float, monthly_revenue: float, monthly_costs: float) -> dict:
    """
    Calculate ROI and profitability metrics for drone operations
    
    Args:
        use_case: Intended use case (agriculture, surveillance, delivery, photography, etc.)
        initial_investment: Initial investment in INR
        monthly_revenue: Expected monthly revenue in INR
        monthly_costs: Monthly operational costs in INR
    
    Returns:
        Dictionary with ROI analysis, break-even timeline, and profitability metrics
    """
    
    monthly_profit = monthly_revenue - monthly_costs
    yearly_profit = monthly_profit * 12
    
    if initial_investment > 0:
        roi_percentage = (yearly_profit / initial_investment) * 100
        
        if monthly_profit > 0:
            break_even_months = initial_investment / monthly_profit
            break_even_years = break_even_months / 12
        else:
            break_even_months = float('inf')
            break_even_years = float('inf')
    else:
        roi_percentage = 0
        break_even_months = 0
        break_even_years = 0
    
    if monthly_profit > 0:
        profitability_status = "Profitable"
        viability = "High" if roi_percentage >= 30 else "Medium" if roi_percentage >= 15 else "Low"
    elif monthly_profit == 0:
        profitability_status = "Break-even"
        viability = "Neutral"
    else:
        profitability_status = "Loss"
        viability = "Not Viable"
    
    use_case_benchmarks = {
        "agriculture": {"avg_roi": 45, "avg_breakeven_months": 18, "growth_potential": "High"},
        "surveillance": {"avg_roi": 35, "avg_breakeven_months": 20, "growth_potential": "High"},
        "delivery": {"avg_roi": 25, "avg_breakeven_months": 24, "growth_potential": "Very High"},
        "photography": {"avg_roi": 40, "avg_breakeven_months": 15, "growth_potential": "Medium"},
        "mapping": {"avg_roi": 38, "avg_breakeven_months": 20, "growth_potential": "High"},
        "inspection": {"avg_roi": 42, "avg_breakeven_months": 18, "growth_potential": "High"}
    }
    
    benchmark = use_case_benchmarks.get(use_case.lower(), {
        "avg_roi": 30,
        "avg_breakeven_months": 24,
        "growth_potential": "Medium"
    })
    
    recommendations = []
    
    if roi_percentage >= benchmark["avg_roi"]:
        recommendations.append(f"✓ Excellent ROI ({roi_percentage:.1f}%)! Above industry average ({benchmark['avg_roi']}%) for {use_case}.")
    elif roi_percentage >= 20:
        recommendations.append(f"✓ Good ROI ({roi_percentage:.1f}%). Consider optimization to reach industry average ({benchmark['avg_roi']}%).")
    elif roi_percentage >= 10:
        recommendations.append(f"⚠️ Moderate ROI ({roi_percentage:.1f}%). Optimization needed to improve profitability.")
    elif roi_percentage > 0:
        recommendations.append(f"⚠️ Low ROI ({roi_percentage:.1f}%). Significant improvements required for viability.")
    else:
        recommendations.append("❗ Negative ROI. Business model needs major restructuring.")
    
    if break_even_months < benchmark["avg_breakeven_months"]:
        recommendations.append(f"✓ Fast break-even timeline ({break_even_months:.1f} months). Better than industry average ({benchmark['avg_breakeven_months']} months).")
    elif break_even_months < 36:
        recommendations.append(f"⚠️ Break-even in {break_even_months:.1f} months. Consider ways to accelerate revenue generation.")
    elif break_even_months != float('inf'):
        recommendations.append(f"❗ Long break-even timeline ({break_even_months:.1f} months). High financial risk.")
    else:
        recommendations.append("❗ Cannot break-even with current model. Immediate action required.")
    
    cost_to_revenue_ratio = (monthly_costs / monthly_revenue * 100) if monthly_revenue > 0 else 0
    if cost_to_revenue_ratio > 70:
        recommendations.append("💡 High operational costs (>70% of revenue). Focus on cost reduction strategies.")
    elif cost_to_revenue_ratio > 50:
        recommendations.append("💡 Moderate operational costs (50-70% of revenue). Room for optimization.")
    else:
        recommendations.append("✓ Good cost management (<50% of revenue).")
    
    recommendations.append(f"📈 {use_case.title()} sector has {benchmark['growth_potential']} growth potential in India.")
    
    if use_case.lower() == "agriculture":
        recommendations.append("💡 Consider government subsidies for agricultural drones (up to 50% under drone schemes).")
    elif use_case.lower() == "delivery":
        recommendations.append("💡 Regulatory approvals pending. Plan for BVLOS (Beyond Visual Line of Sight) certification.")
    elif use_case.lower() == "surveillance":
        recommendations.append("💡 Partner with government agencies and private security firms for steady contracts.")
    
    return {
        "financial_metrics": {
            "initial_investment_inr": initial_investment,
            "monthly_revenue_inr": monthly_revenue,
            "monthly_costs_inr": monthly_costs,
            "monthly_profit_inr": monthly_profit,
            "yearly_profit_inr": yearly_profit,
            "roi_percentage": round(roi_percentage, 2),
            "cost_to_revenue_ratio_percentage": round(cost_to_revenue_ratio, 1)
        },
        "break_even_analysis": {
            "break_even_months": round(break_even_months, 1) if break_even_months != float('inf') else "Not achievable",
            "break_even_years": round(break_even_years, 2) if break_even_years != float('inf') else "Not achievable",
            "profit_after_1_year_inr": yearly_profit,
            "profit_after_3_years_inr": yearly_profit * 3 - initial_investment if yearly_profit > 0 else yearly_profit * 3
        },
        "profitability_assessment": {
            "status": profitability_status,
            "viability": viability,
            "risk_level": "Low" if roi_percentage >= 30 else "Medium" if roi_percentage >= 15 else "High"
        },
        "industry_comparison": {
            "use_case": use_case,
            "your_roi_percentage": round(roi_percentage, 1),
            "industry_avg_roi_percentage": benchmark["avg_roi"],
            "your_breakeven_months": round(break_even_months, 1) if break_even_months != float('inf') else "N/A",
            "industry_avg_breakeven_months": benchmark["avg_breakeven_months"],
            "sector_growth_potential": benchmark["growth_potential"]
        },
        "recommendations": recommendations,
        "next_steps": [
            "Review and optimize operational costs",
            "Explore revenue diversification opportunities",
            "Consider scaling operations to improve margins",
            "Research government subsidies and incentives",
            "Build strategic partnerships for consistent revenue"
        ]
    }
