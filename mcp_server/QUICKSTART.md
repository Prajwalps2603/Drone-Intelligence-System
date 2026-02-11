# MCP Server Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### Step 1: Install MCP Package
```bash
cd mcp_server
pip install mcp
```

### Step 2: Test the Tools
```bash
python test_tools.py
```

You should see all 4 tools pass their tests ✓

### Step 3: Configure Claude Desktop

1. **Find your Claude Desktop config file:**
   - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
   - **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Linux:** `~/.config/claude/claude_desktop_config.json`

2. **Add the MCP server configuration:**

   Copy the contents from `claude_desktop_config.json` in this directory, or manually add:

   ```json
   {
     "mcpServers": {
       "drone-intelligence": {
         "command": "python",
         "args": [
           "FULL_PATH_TO/mcp_server/server.py"
         ]
       }
     }
   }
   ```

   **Important:** Replace `FULL_PATH_TO` with your actual path. Use forward slashes (/) even on Windows.

3. **Save the file**

### Step 4: Restart Claude Desktop

Close and reopen Claude Desktop completely.

### Step 5: Test in Claude

Try these example prompts:

```
Calculate flight time for a 1.5kg drone with 5000mAh battery 
and 0.5kg payload in windy weather
```

```
What's the ROI for an agriculture drone with 500k investment, 
80k monthly revenue, and 35k monthly costs?
```

```
Check compliance for a 2.5kg photography drone flying at 100m in urban areas
```

```
Recommend drones for agriculture with 600k budget, 20 min flight time, 
and 15kg payload
```

## ✅ Verification

If configured correctly, Claude will:
- Show a "Using tools: [tool_name]" indicator when using the tools
- Return detailed JSON responses with calculations and recommendations
- Access all 4 drone intelligence tools

## 🔧 Troubleshooting

### Tools not appearing in Claude?

1. **Check Python path:**
   ```bash
   python --version
   ```
   Should be Python 3.10+

2. **Verify MCP installation:**
   ```bash
   pip show mcp
   ```

3. **Check config file syntax:**
   - Must be valid JSON
   - Use forward slashes in paths
   - No trailing commas

4. **Check Claude Desktop logs:**
   - Windows: `%APPDATA%\Claude\logs\`
   - macOS: `~/Library/Logs/Claude/`
   - Linux: `~/.config/claude/logs/`

### Import errors?

```bash
cd mcp_server
pip install -r requirements.txt
```

### Still not working?

1. Restart Claude Desktop completely (not just close window)
2. Try running the server manually to see errors:
   ```bash
   python server.py
   ```
3. Check that the path in config points to `server.py`, not the directory

## 📖 Full Documentation

See [README.md](README.md) for complete documentation including:
- Detailed tool specifications
- All input/output parameters
- Architecture details
- Development guide

## 🎯 What You Get

Once configured, you'll have access to:

- **🚁 Flight Calculator** - Estimate flight time, range, and get safety recommendations
- **💰 ROI Calculator** - Analyze profitability and break-even for drone operations
- **✅ Compliance Checker** - Validate against Indian DGCA regulations
- **🔍 Drone Selector** - Get personalized drone recommendations

All directly accessible in your Claude Desktop conversations!
