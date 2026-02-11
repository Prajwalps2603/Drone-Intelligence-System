# Drone Intelligence MCP Server

Model Context Protocol (MCP) server providing intelligent tools for drone operations, compliance checking, ROI analysis, and drone selection.

## Features

### 🚁 Four Intelligent Tools

1. **Flight Time Calculator**
   - Calculates estimated flight time based on battery, weight, and weather
   - Provides safety margins and recommendations
   - Accounts for weather conditions (calm, windy, rainy)

2. **ROI Calculator**
   - Analyzes profitability and ROI for drone operations
   - Compares against industry benchmarks
   - Provides break-even analysis and financial projections

3. **Compliance Checker**
   - Validates compliance with Indian DGCA drone regulations
   - Identifies required permits and licenses
   - Provides location-based restrictions and recommendations

4. **Drone Selector**
   - Recommends best drones based on requirements
   - Scores drones by suitability
   - Compares specifications and provides alternatives

## Installation

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Setup

1. **Install dependencies:**
   ```bash
   cd mcp_server
   pip install -r requirements.txt
   ```

2. **Configure Claude Desktop:**
   
   Edit your Claude Desktop configuration file:
   - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
   - **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Linux:** `~/.config/claude/claude_desktop_config.json`

   Add the MCP server configuration:
   ```json
   {
     "mcpServers": {
       "drone-intelligence": {
         "command": "python",
         "args": [
           "C:/Users/prajw/OneDrive/Desktop/New folder (2)/drone-intelligence-system/mcp_server/server.py"
         ],
         "env": {}
       }
     }
   }
   ```

   **Note:** Update the path to match your actual installation directory.

3. **Restart Claude Desktop** to load the MCP server.

## Usage

Once configured, you can use the tools directly in Claude Desktop conversations:

### Example Prompts

**Flight Time Calculation:**
```
Calculate flight time for a 1.5kg drone with 5000mAh battery, 
carrying 0.5kg payload in windy conditions.
```

**ROI Analysis:**
```
Calculate ROI for an agricultural drone operation with 500,000 INR 
initial investment, 80,000 INR monthly revenue, and 35,000 INR monthly costs.
```

**Compliance Check:**
```
Check compliance for a 2.5kg drone with camera, planning to fly at 
100m altitude in urban areas for photography purposes.
```

**Drone Selection:**
```
Recommend drones for agricultural spraying with 600,000 INR budget, 
need 20 minutes flight time, 8km range, and 15kg payload capacity.
```

## Tool Specifications

### 1. calculate_flight_time

**Input:**
- `battery_capacity` (number, required): Battery capacity in mAh
- `drone_weight` (number, required): Drone weight in kg
- `payload_weight` (number, required): Payload weight in kg
- `weather` (string, optional): Weather conditions - "calm", "windy", or "rainy" (default: "calm")

**Output:**
- Flight time estimates (actual and safe)
- Range calculations
- Weather impact analysis
- Payload ratio assessment
- Battery consumption metrics
- Detailed recommendations

### 2. calculate_roi

**Input:**
- `use_case` (string, required): Use case (e.g., "agriculture", "photography", "delivery")
- `initial_investment` (number, required): Initial investment in INR
- `monthly_revenue` (number, required): Expected monthly revenue in INR
- `monthly_costs` (number, required): Monthly operational costs in INR

**Output:**
- Financial metrics (ROI%, profitability, margins)
- Break-even analysis (timeline, projections)
- Industry comparison benchmarks
- Viability assessment
- Detailed recommendations

### 3. check_compliance

**Input:**
- `drone_weight` (number, required): Total drone weight in kg
- `max_altitude` (number, optional): Maximum planned altitude in meters (default: 120)
- `use_case` (string, required): Intended use case
- `location` (string, required): Operating location (e.g., "urban", "rural", "restricted")
- `has_camera` (boolean, optional): Whether drone has camera (default: false)

**Output:**
- Compliance status and percentage
- Weight category classification
- Required permits and licenses
- Location-based restrictions
- Violations and warnings
- Detailed recommendations
- Useful regulatory links

### 4. select_drone

**Input:**
- `use_case` (string, required): Intended use case
- `budget` (number, required): Maximum budget in INR
- `required_flight_time` (number, optional): Minimum flight time in minutes (default: 20)
- `required_range` (number, optional): Minimum range in km (default: 5)
- `payload_capacity` (number, optional): Required payload in kg (default: 0)
- `camera_required` (boolean, optional): Whether camera is required (default: false)

**Output:**
- Top 5 drone recommendations ranked by suitability
- Detailed specifications for each drone
- Suitability scores and comparisons
- Pros and cons analysis
- Budget utilization metrics
- Alternative options if no perfect matches

## Architecture

```
mcp_server/
├── server.py              # Main MCP server with tool definitions
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── tools/
    ├── __init__.py       # Package initialization
    ├── flight_calculator.py    # Flight time calculations
    ├── roi_calculator.py       # ROI and profitability analysis
    ├── compliance_checker.py   # DGCA compliance validation
    └── drone_selector.py       # Drone recommendation engine
```

## Technical Details

- **Protocol:** Model Context Protocol (MCP)
- **Transport:** stdio-based communication
- **Language:** Python 3.10+
- **Framework:** mcp.server
- **Output Format:** JSON

## Troubleshooting

### Server Not Appearing in Claude Desktop

1. Verify the path in `claude_desktop_config.json` is correct
2. Ensure Python is in your system PATH
3. Check that all dependencies are installed
4. Restart Claude Desktop
5. Check Claude Desktop logs for errors

### Import Errors

```bash
# From mcp_server directory
pip install -r requirements.txt
```

### Tool Execution Errors

- Verify all required parameters are provided
- Check data types match specifications
- Ensure numeric values are valid (positive where required)

## Development

### Adding New Tools

1. Create tool function in `tools/` directory
2. Add tool schema to `TOOLS` list in `server.py`
3. Add tool routing in `call_tool()` handler
4. Update `tools/__init__.py` exports
5. Document in this README

### Testing Tools Locally

```bash
cd mcp_server
python server.py
```

Then send test requests via stdin in MCP format.

## Compliance Note

This server provides information about Indian DGCA drone regulations (Drone Rules 2021). Always verify current regulations at:
- Digital Sky Platform: https://digitalsky.dgca.gov.in/
- DGCA Official Portal: https://www.dgca.gov.in/

## License

Part of the Drone Intelligence System project.

## Support

For issues or questions, refer to the main project documentation.
