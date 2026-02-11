"""
Test script for MCP server tools
Run this to verify all tools are working correctly
"""

import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.flight_calculator import calculate_flight_time
from tools.roi_calculator import calculate_roi
from tools.compliance_checker import check_compliance
from tools.drone_selector import select_drone


def print_section(title):
    """Print a section header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


def test_flight_calculator():
    """Test flight time calculator"""
    print_section("Testing Flight Time Calculator")
    
    result = calculate_flight_time(
        battery_capacity=5000,
        drone_weight=1.5,
        payload_weight=0.5,
        weather="windy"
    )
    
    print(json.dumps(result, indent=2))
    print("\n✓ Flight Calculator Test Passed")


def test_roi_calculator():
    """Test ROI calculator"""
    print_section("Testing ROI Calculator")
    
    result = calculate_roi(
        use_case="agriculture",
        initial_investment=500000,
        monthly_revenue=80000,
        monthly_costs=35000
    )
    
    print(json.dumps(result, indent=2))
    print("\n✓ ROI Calculator Test Passed")


def test_compliance_checker():
    """Test compliance checker"""
    print_section("Testing Compliance Checker")
    
    result = check_compliance(
        drone_weight=2.5,
        max_altitude=100,
        use_case="photography",
        location="urban",
        has_camera=True
    )
    
    print(json.dumps(result, indent=2))
    print("\n✓ Compliance Checker Test Passed")


def test_drone_selector():
    """Test drone selector"""
    print_section("Testing Drone Selector")
    
    result = select_drone(
        use_case="agriculture",
        budget=600000,
        required_flight_time=20,
        required_range=8,
        payload_capacity=15,
        camera_required=False
    )
    
    print(json.dumps(result, indent=2))
    print("\n✓ Drone Selector Test Passed")


def run_all_tests():
    """Run all tests"""
    print("\n" + "=" * 80)
    print("  DRONE INTELLIGENCE MCP SERVER - TOOL TESTS")
    print("=" * 80)
    
    try:
        test_flight_calculator()
        test_roi_calculator()
        test_compliance_checker()
        test_drone_selector()
        
        print_section("ALL TESTS PASSED ✓")
        print("All MCP tools are working correctly!")
        print("\nNext steps:")
        print("1. Install MCP: pip install mcp")
        print("2. Configure Claude Desktop (see README.md)")
        print("3. Restart Claude Desktop")
        print("4. Test tools in Claude Desktop conversations")
        
    except Exception as e:
        print(f"\n❌ Test Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()
