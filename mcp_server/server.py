"""
MCP Server for Drone Intelligence System
Provides tools for flight calculations, ROI analysis, compliance checking, and drone selection
"""

import json
import asyncio
from typing import Any, Dict, List
from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio

from tools.flight_calculator import calculate_flight_time
from tools.roi_calculator import calculate_roi
from tools.compliance_checker import check_compliance
from tools.drone_selector import select_drone

app = Server("drone-intelligence-mcp")

TOOLS = [
    Tool(
        name="calculate_flight_time",
        description="Calculate estimated flight time, range, and get recommendations based on drone specifications and weather conditions",
        inputSchema={
            "type": "object",
            "properties": {
                "battery_capacity": {
                    "type": "number",
                    "description": "Battery capacity in mAh (e.g., 5000)"
                },
                "drone_weight": {
                    "type": "number",
                    "description": "Drone weight in kg (e.g., 1.5)"
                },
                "payload_weight": {
                    "type": "number",
                    "description": "Payload weight in kg (e.g., 0.5)"
                },
                "weather": {
                    "type": "string",
                    "enum": ["calm", "windy", "rainy"],
                    "description": "Weather conditions (calm, windy, or rainy)",
                    "default": "calm"
                }
            },
            "required": ["battery_capacity", "drone_weight", "payload_weight"]
        }
    ),
    Tool(
        name="calculate_roi",
        description="Calculate ROI, break-even analysis, and profitability metrics for drone operations",
        inputSchema={
            "type": "object",
            "properties": {
                "use_case": {
                    "type": "string",
                    "description": "Intended use case (e.g., 'agriculture', 'surveillance', 'delivery', 'photography')"
                },
                "initial_investment": {
                    "type": "number",
                    "description": "Initial investment amount in INR"
                },
                "monthly_revenue": {
                    "type": "number",
                    "description": "Expected monthly revenue in INR"
                },
                "monthly_costs": {
                    "type": "number",
                    "description": "Monthly operational costs in INR"
                }
            },
            "required": ["use_case", "initial_investment", "monthly_revenue", "monthly_costs"]
        }
    ),
    Tool(
        name="check_compliance",
        description="Check DGCA compliance status, required permits, and restrictions for drone operations in India",
        inputSchema={
            "type": "object",
            "properties": {
                "drone_weight": {
                    "type": "number",
                    "description": "Drone weight in kg"
                },
                "max_altitude": {
                    "type": "number",
                    "description": "Maximum intended flight altitude in meters",
                    "default": 120
                },
                "use_case": {
                    "type": "string",
                    "description": "Intended use case (e.g., 'commercial', 'recreational', 'research')"
                },
                "location": {
                    "type": "string",
                    "description": "Intended operation location (e.g., 'Bangalore', 'Mumbai')"
                },
                "has_camera": {
                    "type": "boolean",
                    "description": "Does the drone have a camera?",
                    "default": false
                }
            },
            "required": ["drone_weight", "use_case", "location"]
        }
    ),
    Tool(
        name="select_drone",
        description="Get drone recommendations based on use case, budget, and technical requirements",
        inputSchema={
            "type": "object",
            "properties": {
                "use_case": {
                    "type": "string",
                    "description": "Primary use case (e.g., 'agriculture', 'photography', 'surveillance', 'mapping', 'delivery')"
                },
                "budget": {
                    "type": "number",
                    "description": "Budget in INR"
                },
                "required_flight_time": {
                    "type": "number",
                    "description": "Minimum required flight time in minutes",
                    "default": 20
                },
                "required_range": {
                    "type": "number",
                    "description": "Minimum required range in km",
                    "default": 5
                },
                "payload_capacity": {
                    "type": "number",
                    "description": "Required payload capacity in kg",
                    "default": 0
                },
                "camera_required": {
                    "type": "boolean",
                    "description": "Is camera required?",
                    "default": false
                }
            },
            "required": ["use_case", "budget"]
        }
    )
]


@app.list_tools()
async def list_tools() -> List[Tool]:
    """List all available tools"""
    return TOOLS


@app.call_tool()
async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
    """Execute the requested tool"""
    
    try:
        if name == "calculate_flight_time":
            result = calculate_flight_time(
                battery_capacity=arguments.get("battery_capacity"),
                drone_weight=arguments.get("drone_weight"),
                payload_weight=arguments.get("payload_weight"),
                weather=arguments.get("weather", "calm")
            )
            
        elif name == "calculate_roi":
            result = calculate_roi(
                use_case=arguments.get("use_case"),
                initial_investment=arguments.get("initial_investment"),
                monthly_revenue=arguments.get("monthly_revenue"),
                monthly_costs=arguments.get("monthly_costs")
            )
            
        elif name == "check_compliance":
            result = check_compliance(
                drone_weight=arguments.get("drone_weight"),
                max_altitude=arguments.get("max_altitude", 120),
                use_case=arguments.get("use_case"),
                location=arguments.get("location"),
                has_camera=arguments.get("has_camera", False)
            )
            
        elif name == "select_drone":
            result = select_drone(
                use_case=arguments.get("use_case"),
                budget=arguments.get("budget"),
                required_flight_time=arguments.get("required_flight_time", 20),
                required_range=arguments.get("required_range", 5),
                payload_capacity=arguments.get("payload_capacity", 0),
                camera_required=arguments.get("camera_required", False)
            )
            
        else:
            return [TextContent(
                type="text",
                text=f"Unknown tool: {name}"
            )]
        
        response_text = json.dumps(result, indent=2)
        return [TextContent(
            type="text",
            text=response_text
        )]
        
    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Error executing tool {name}: {str(e)}"
        )]


async def main():
    """Run the MCP server"""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
