# 🔴 WebSocket Live KPIs Implementation

## Overview
Real-time dashboard updates using WebSocket connection between FastAPI backend and React frontend.

## 🚀 Features

### 1. **Live KPI Updates** 📊
- **Active Drones Count** - Updates when drone status changes
- **Mission Count** - Updates when new missions start
- **Compliance Score** - Updates when compliance checks run
- **Query & Calculation Stats** - Updates in real-time

### 2. **Live Notifications** 🔔
- Toast notifications for important events
- Mission start alerts
- Drone status changes
- System alerts
- Weather warnings

### 3. **Connection Status Indicator** 🟢
- Green "LIVE" badge when connected
- Red "Offline" badge when disconnected
- Auto-reconnection with exponential backoff

## 📡 How It Works

### Backend (FastAPI)
```python
@app.websocket("/ws/kpi")
async def websocket_kpi(websocket: WebSocket):
    """WebSocket endpoint for live KPI updates"""
    # Accept connection
    await manager.connect(websocket)
    
    # Send updates every 3-8 seconds
    while True:
        # Update KPI data
        kpi_data = { ... }
        
        # Broadcast to all clients
        await websocket.send_json({
            "type": "kpi_update",
            "data": kpi_data,
            "timestamp": datetime.now().isoformat()
        })
        
        await asyncio.sleep(random.randint(3, 8))
```

### Frontend (React)
```javascript
// Custom hook for WebSocket connection
const { data, isConnected } = useWebSocket('ws://localhost:8000/ws/kpi');

// Listen for updates
useEffect(() => {
  if (data && data.type === 'kpi_update') {
    // Update stats
    setStats(data.data);
    
    // Show notification
    showNotification(data.data.alerts);
  }
}, [data]);
```

## 🎯 Components Updated

### 1. Navbar.jsx
- Added WebSocket connection
- Live indicator badge (🟢 LIVE / 🔴 Offline)
- Real-time stats update with flash animation
- Extra stats section (Active Drones, Missions Today)

### 2. App.js
- WebSocket listener for notifications
- Notification container
- Toast management

### 3. New Components
- **useWebSocket.js** - Custom hook for WebSocket connection
- **LiveNotification.jsx** - Toast notification component
- **LiveNotification.css** - Notification styles

## 🔧 Setup & Usage

### 1. Start Backend
```bash
cd api
uvicorn main:app --reload
```

### 2. Start Frontend
```bash
cd drone-intel-dashboard
npm start
```

### 3. Open Dashboard
Navigate to `http://localhost:3001`

## 📊 Live Events

### Mission Start Event
```javascript
{
  type: "mission_start",
  message: "🚁 New mission started - Mission #1249",
  timestamp: "2026-02-08T10:30:00"
}
```

### Drone Status Event
```javascript
{
  type: "drone_status",
  message: "✈️ Active drones updated: 12",
  timestamp: "2026-02-08T10:31:00"
}
```

### System Alert Event
```javascript
{
  type: "system_alert",
  message: "⚠️ Weather condition changed - Wind speed increased",
  timestamp: "2026-02-08T10:32:00"
}
```

## 🎨 Visual Indicators

### Connection Status
- **🟢 Green Dot + "LIVE"** - Connected, receiving updates
- **🔴 Red Dot + "Offline"** - Disconnected

### Update Animations
- **Flash Animation** - Stats flash blue when updated
- **Pulse Animation** - Live dot pulses continuously
- **Slide Animation** - Notifications slide in from right

## 🔄 Auto-Reconnection

The WebSocket automatically reconnects if connection is lost:

1. **Attempt 1** - Wait 2 seconds
2. **Attempt 2** - Wait 4 seconds
3. **Attempt 3** - Wait 8 seconds
4. **Attempt 4** - Wait 16 seconds
5. **Attempt 5** - Wait 30 seconds
6. **Max attempts reached** - Show error message

## 📝 Data Flow

```
Backend (FastAPI)
    ↓
WebSocket (/ws/kpi)
    ↓
useWebSocket Hook
    ↓
React Components (Navbar, App)
    ↓
UI Updates (Stats, Notifications)
```

## 🎯 Use Cases

### Trading Dashboard
- Real-time stock prices
- Order execution alerts
- Portfolio updates

### Monitoring System
- Server status updates
- Error alerts
- Resource usage

### Flight Dashboard
- Aircraft positions
- Weather updates
- Flight status changes

### Control Room
- Equipment status
- Alarm notifications
- System health

## 🔐 Security Notes

- WebSocket uses `ws://` for development
- Use `wss://` (WebSocket Secure) in production
- Add authentication token in WebSocket headers
- Validate all incoming data

## 🐛 Troubleshooting

### Connection Issues
1. Ensure backend is running on port 8000
2. Check CORS settings in FastAPI
3. Verify WebSocket URL is correct

### No Updates
1. Check browser console for errors
2. Verify WebSocket connection status
3. Check backend logs

### Notifications Not Showing
1. Verify alert data structure
2. Check notification z-index
3. Clear browser cache

## 📚 Next Steps

1. Add authentication to WebSocket
2. Implement message acknowledgment
3. Add connection quality indicator
4. Create admin panel for broadcasting
5. Add sound alerts for critical events

## 🎉 Benefits

✅ **No Polling** - Eliminates constant API calls
✅ **Instant Updates** - Data appears immediately
✅ **Low Latency** - Sub-second update times
✅ **Bidirectional** - Can send and receive data
✅ **Efficient** - Single persistent connection

---

**Created by:** Drone Intelligence System Team  
**Date:** February 8, 2026  
**Version:** 1.0.0
