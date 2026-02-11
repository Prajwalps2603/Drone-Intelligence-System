# Drone Intelligence System Dashboard

A modern, professional React dashboard for India's comprehensive drone knowledge hub with glassmorphism design.

## Quick Start

### Option 1: Direct Browser (Recommended for Testing)

No install needed. Open the standalone file:

1. Locate [index.html](index.html) in the project root.
2. Double-click to open in a modern browser.

This loads React via CDN and mounts the dashboard defined in [DroneIntelligenceDashboard.jsx](DroneIntelligenceDashboard.jsx).

### Option 2: Local Development Server

Using Python:

```bash
python -m http.server 8000
```

Using Node.js:

```bash
npx serve .
```

Then open http://localhost:8000 in your browser.

## Features

- AI Chat Assistant with glass message bubbles
- Flight Time Calculator (weight, battery, weather multiplier)
- ROI Calculator (profit, break-even, yearly ROI)
- Compliance Checker (DGCA highlights)
- Drone Selector (compare specs & price)
- Analytics Dashboard (sample metrics)

## Design Specs

- Blue→Purple gradient accents, dark slate background
- Glassmorphism via backdrop blur and subtle borders
- Animated active tab flash, dropdown slide open
- Responsive grid: 1/2/3 columns for mobile/tablet/desktop

## Customization

- Update profile info in the dropdown in [DroneIntelligenceDashboard.jsx](DroneIntelligenceDashboard.jsx).
- Tweak glass variables in the `<style>` block inside [index.html](index.html).
- Add nav items by extending `navItems` in [DroneIntelligenceDashboard.jsx](DroneIntelligenceDashboard.jsx).

## Notes

- The CRA app under [src](src) remains untouched; the standalone variant is separate for quick demos.
