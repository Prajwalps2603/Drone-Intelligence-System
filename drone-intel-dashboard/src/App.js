import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider } from './context/ThemeContext';
import { ActivityProvider } from './context/ActivityContext';
import Navbar from './components/Navbar/Navbar';
import FloatingChatBot from './components/common/FloatingChatBot';
import HomePage from './pages/HomePage';
import ChatPage from './pages/ChatPage';
import CalculatorsPage from './pages/CalculatorsPage';
import RegulationsPage from './pages/RegulationsPage';
import DatabasePage from './pages/DatabasePage';
import AnalyticsPage from './pages/AnalyticsPage';
import './App.css';
import './styles/global.css';

function App() {
  return (
    <ThemeProvider>
      <ActivityProvider>
        <Router future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
          <div className="app">
            <Navbar />
            <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/chat" element={<ChatPage />} />
            <Route path="/calculators" element={<CalculatorsPage />} />
            <Route path="/regulations" element={<RegulationsPage />} />
            <Route path="/database" element={<DatabasePage />} />
            <Route path="/analytics" element={<AnalyticsPage />} />
          </Routes>
          <FloatingChatBot />
        </div>
      </Router>
      </ActivityProvider>
    </ThemeProvider>
  );
}

export default App;