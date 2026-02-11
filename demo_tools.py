"""
DEMO: How Compliance Checker and Drone Selector Work
Run this to see live examples of both tools
"""

import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp_server.tools.compliance_checker import check_compliance
from mcp_server.tools.drone_selector import select_drone


def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def demo_compliance_checker():
    """Demonstrate the Compliance Checker"""
    print_header("COMPLIANCE CHECKER - HOW IT WORKS")
    
    print("📋 This tool checks your drone against Indian DGCA regulations\n")
    
    print("EXAMPLE 1: Photography Drone in Urban Area")
    print("-" * 60)
    print("Input:")
    print("  • Drone Weight: 2.5 kg")
    print("  • Max Altitude: 100 meters")
    print("  • Use Case: Photography")
    print("  • Location: Urban")
    print("  • Has Camera: Yes")
    
    result = check_compliance(
        drone_weight=2.5,
        max_altitude=100,
        use_case="photography",
        location="urban",
        has_camera=True
    )
    
    print("\nOutput:")
    print(f"  • Compliance Status: {result['compliance_summary']['status']}")
    print(f"  • Weight Category: {result['weight_classification']['category']}")
    print(f"  • Can Operate: {'✅ Yes' if result['compliance_summary']['can_operate'] else '❌ No'}")
    print(f"\nRequired Permits: ({len(result['required_permits'])} total)")
    for permit in result['required_permits'][:3]:
        print(f"  • {permit}")
    print(f"\nRecommendations: ({len(result['recommendations'])} total)")
    for rec in result['recommendations'][:3]:
        print(f"  {rec}")
    
    print("\n" + "="*60)
    print("EXAMPLE 2: Nano Drone for Hobby")
    print("-" * 60)
    print("Input:")
    print("  • Drone Weight: 0.24 kg")
    print("  • Max Altitude: 80 meters")
    print("  • Use Case: Hobby")
    print("  • Location: Rural")
    print("  • Has Camera: No")
    
    result = check_compliance(
        drone_weight=0.24,
        max_altitude=80,
        use_case="hobby",
        location="rural",
        has_camera=False
    )
    
    print("\nOutput:")
    print(f"  • Compliance Status: {result['compliance_summary']['status']}")
    print(f"  • Weight Category: {result['weight_classification']['category']}")
    print(f"  • Can Operate: {'✅ Yes' if result['compliance_summary']['can_operate'] else '❌ No'}")
    print(f"  • Required Permits: {result['required_permits']}")
    
    print("\n" + "="*60)
    print("EXAMPLE 3: Agricultural Spraying Drone")
    print("-" * 60)
    print("Input:")
    print("  • Drone Weight: 25 kg")
    print("  • Max Altitude: 120 meters")
    print("  • Use Case: Agriculture")
    print("  • Location: Rural")
    print("  • Has Camera: No")
    
    result = check_compliance(
        drone_weight=25,
        max_altitude=120,
        use_case="agriculture",
        location="rural",
        has_camera=False
    )
    
    print("\nOutput:")
    print(f"  • Compliance Status: {result['compliance_summary']['status']}")
    print(f"  • Weight Category: {result['weight_classification']['category']}")
    print(f"  • Violations: {result['compliance_summary']['violations']}")
    print(f"  • Warnings: {result['compliance_summary']['warnings']}")


def demo_drone_selector():
    """Demonstrate the Drone Selector"""
    print_header("DRONE SELECTOR - HOW IT WORKS")
    
    print("🔍 This tool recommends drones based on your requirements\n")
    
    print("EXAMPLE 1: Professional Photography Business")
    print("-" * 60)
    print("Input:")
    print("  • Use Case: Photography")
    print("  • Budget: ₹200,000")
    print("  • Required Flight Time: 30 minutes")
    print("  • Required Range: 10 km")
    print("  • Payload Capacity: 0.5 kg")
    print("  • Camera Required: Yes")
    
    result = select_drone(
        use_case="photography",
        budget=200000,
        required_flight_time=30,
        required_range=10,
        payload_capacity=0.5,
        camera_required=True
    )
    
    print(f"\nOutput: {result['total_matches']} drones match your requirements")
    print("\nTop 3 Recommendations:")
    for rec in result['recommendations'][:3]:
        print(f"\n  {rec['rank']}. {rec['name']} (Score: {rec['suitability_score']}/100)")
        print(f"     • Price: ₹{rec['price_inr']:,} ({rec['budget_utilization_percentage']}% of budget)")
        print(f"     • Flight Time: {rec['flight_time_minutes']} min")
        print(f"     • Range: {rec['range_km']} km")
        print(f"     • Camera: {rec['camera']}")
        print(f"     • Pros: {', '.join(rec['pros'][:2])}")
    
    if result['recommendations']:
        print(f"\nComparison Summary:")
        print(f"  • Best Overall: {result['comparison_summary']['best_overall']}")
        print(f"  • Best Value: {result['comparison_summary']['best_value']}")
        print(f"  • Longest Flight: {result['comparison_summary']['longest_flight']}")
    
    print("\n" + "="*60)
    print("EXAMPLE 2: Agricultural Spraying Operations")
    print("-" * 60)
    print("Input:")
    print("  • Use Case: Agriculture")
    print("  • Budget: ₹600,000")
    print("  • Required Flight Time: 15 minutes")
    print("  • Required Range: 5 km")
    print("  • Payload Capacity: 15 kg")
    print("  • Camera Required: No")
    
    result = select_drone(
        use_case="agriculture",
        budget=600000,
        required_flight_time=15,
        required_range=5,
        payload_capacity=15,
        camera_required=False
    )
    
    print(f"\nOutput: {result['total_matches']} drones match your requirements")
    if result['recommendations']:
        print("\nRecommended Drones:")
        for rec in result['recommendations'][:2]:
            print(f"\n  • {rec['name']}")
            print(f"    Price: ₹{rec['price_inr']:,}")
            print(f"    Payload: {rec['payload_kg']} kg")
            print(f"    Flight Time: {rec['flight_time_minutes']} min")
    else:
        print("\n⚠️ No drones match all requirements")
        print("Recommendations:")
        for rec in result['general_recommendations'][:3]:
            print(f"  {rec}")
    
    print("\n" + "="*60)
    print("EXAMPLE 3: Budget Hobbyist")
    print("-" * 60)
    print("Input:")
    print("  • Use Case: Hobby")
    print("  • Budget: ₹60,000")
    print("  • Required Flight Time: 25 minutes")
    print("  • Required Range: 8 km")
    print("  • Payload Capacity: 0.2 kg")
    print("  • Camera Required: Yes")
    
    result = select_drone(
        use_case="hobby",
        budget=60000,
        required_flight_time=25,
        required_range=8,
        payload_capacity=0.2,
        camera_required=True
    )
    
    print(f"\nOutput: {result['total_matches']} drones match your requirements")
    if result['recommendations']:
        rec = result['recommendations'][0]
        print(f"\nBest Match: {rec['name']}")
        print(f"  • Price: ₹{rec['price_inr']:,}")
        print(f"  • Suitability Score: {rec['suitability_score']}/100")
        print(f"  • Weight Category: {rec['weight_kg']} kg (Nano drone - no registration needed)")


def show_how_it_works():
    """Explain the workflow"""
    print_header("🚀 HOW TO USE THESE TOOLS")
    
    print("""
There are THREE ways to use these tools:

1️⃣  DIRECT PYTHON IMPORT (Current Demo)
   -------------------------------------------
   from mcp_server.tools.compliance_checker import check_compliance
   from mcp_server.tools.drone_selector import select_drone
   
   result = check_compliance(
       drone_weight=2.5,
       max_altitude=100,
       use_case="photography",
       location="urban",
       has_camera=True
   )

2️⃣  VIA FASTAPI BACKEND (Web Dashboard)
   -------------------------------------------
   POST http://localhost:8000/check-compliance
   POST http://localhost:8000/select-drone
   
   Used by the React dashboard for web interface

3️⃣  VIA MCP SERVER (Claude Desktop)
   -------------------------------------------
   Install: pip install mcp
   Configure: claude_desktop_config.json
   
   Then chat with Claude:
   "Check compliance for my 2.5kg photography drone in urban area"
   "Recommend drones for agriculture with 600k budget"
   
   Claude will automatically call these tools!

📖 See mcp_server/QUICKSTART.md for MCP setup details
""")


def main():
    """Run all demos"""
    print("\n" + "🚁"*40)
    print("  DRONE INTELLIGENCE TOOLS - LIVE DEMONSTRATION")
    print("🚁"*40)
    
    show_how_it_works()
    
    input("\nPress Enter to see Compliance Checker examples...")
    demo_compliance_checker()
    
    input("\n\nPress Enter to see Drone Selector examples...")
    demo_drone_selector()
    
    print("\n" + "="*80)
    print("  ✅ DEMO COMPLETE!")
    print("="*80)
    print("\n💡 Next Steps:")
    print("   1. Try modifying the examples in this script")
    print("   2. Test via FastAPI: python api/main.py")
    print("   3. Setup MCP for Claude Desktop: see mcp_server/QUICKSTART.md")
    print("   4. Check test_tools.py for more examples\n")


if __name__ == "__main__":
    main()
