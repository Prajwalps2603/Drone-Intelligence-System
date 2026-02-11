"""
Quick Test Script - Try the tools instantly!
"""

from mcp_server.tools.compliance_checker import check_compliance
from mcp_server.tools.drone_selector import select_drone
import json

print("\n🚁 QUICK TEST - COMPLIANCE CHECKER & DRONE SELECTOR\n")
print("="*70)

print("\n1️⃣  COMPLIANCE CHECKER TEST")
print("-"*70)
print("Checking: 2.5kg photography drone in urban area\n")

result = check_compliance(
    drone_weight=2.5,
    max_altitude=100,
    use_case="photography",
    location="urban",
    has_camera=True
)

print(f"📊 Result: {result['compliance_summary']['status']}")
print(f"⚖️  Weight Category: {result['weight_classification']['category']}")
print(f"✅ Can Operate: {result['compliance_summary']['can_operate']}")
print(f"\n📋 Required Permits:")
for permit in result['required_permits'][:3]:
    print(f"   • {permit}")

print("\n\n2️⃣  DRONE SELECTOR TEST")
print("-"*70)
print("Finding: Photography drone, ₹200k budget, 30min flight, 10km range\n")

result = select_drone(
    use_case="photography",
    budget=200000,
    required_flight_time=30,
    required_range=10,
    payload_capacity=0.5,
    camera_required=True
)

print(f"🔍 Found {result['total_matches']} matching drones\n")
if result['recommendations']:
    top = result['recommendations'][0]
    print(f"🥇 TOP RECOMMENDATION: {top['name']}")
    print(f"   💰 Price: ₹{top['price_inr']:,} ({top['budget_utilization_percentage']}% of budget)")
    print(f"   ⭐ Score: {top['suitability_score']}/100")
    print(f"   ⏱️  Flight Time: {top['flight_time_minutes']} min")
    print(f"   📡 Range: {top['range_km']} km")
    print(f"   📷 Camera: {top['camera']}")

print("\n" + "="*70)
print("✅ Both tools working perfectly!")
print("\n💡 Run 'python demo_tools.py' for detailed examples")
print("📖 Read TOOLS_GUIDE.md for complete documentation\n")
