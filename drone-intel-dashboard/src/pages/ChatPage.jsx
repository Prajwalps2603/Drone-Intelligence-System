import React, { useState, useRef, useEffect } from 'react';
import GlassCard from '../components/common/GlassCard';
import ActionButton from '../components/common/ActionButton';
import Icons from '../components/common/Icons';
import { useActivity } from '../context/ActivityContext';
import { sendChatMessage, checkChatHealth } from '../services/chatService';
import './ChatPage.css';

const ChatPage = () => {
  const { addActivity } = useActivity();
  const [messages, setMessages] = useState(() => {
    const saved = localStorage.getItem('drone-chat-history');
    if (saved) {
      try {
        const parsed = JSON.parse(saved);
        return parsed.map(msg => ({
          ...msg,
          timestamp: new Date(msg.timestamp)
        }));
      } catch (e) {
        console.error('Error loading chat history:', e);
      }
    }
    return [
      {
        from: 'ai',
        text: '🚁 Welcome to RAG-Powered Drone Intelligence AI Chat! I have access to comprehensive knowledge about Indian drone regulations, use cases, technical specifications, and business opportunities. Ask me anything!',
        timestamp: new Date()
      }
    ];
  });
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [userIsTyping, setUserIsTyping] = useState(false);
  const [ragStatus, setRagStatus] = useState({ configured: false, docs: 0 });
  const messagesEndRef = useRef(null);
  const typingTimeoutRef = useRef(null);

  useEffect(() => {
    localStorage.setItem('drone-chat-history', JSON.stringify(messages));
  }, [messages]);

  useEffect(() => {
    const checkHealth = async () => {
      try {
        const health = await checkChatHealth();
        setRagStatus({
          configured: health.gemini_configured,
          docs: health.vector_db_docs
        });
      } catch (error) {
        console.error('Error checking RAG health:', error);
      }
    };
    checkHealth();
  }, []);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const quickQuestions = [
    'What are DGCA Drone Rules 2021?',
    'How to register a drone in India?',
    'Best drones for agriculture?',
    'What is a no-fly zone?'
  ];

  const handleSend = async () => {
    const text = input.trim();
    if (!text) return;

    const userMessage = {
      from: 'user',
      text,
      timestamp: new Date()
    };

    setMessages([...messages, userMessage]);
    setInput('');
    setIsTyping(true);

    const shortQuery = text.length > 50 ? text.substring(0, 50) + '...' : text;
    addActivity(`Asked: "${shortQuery}"`, 'Chat');

    const conversationHistory = messages.slice(-10).map(msg => ({
      role: msg.from === 'user' ? 'user' : 'assistant',
      content: msg.text
    }));

    try {
      const response = await sendChatMessage(text, conversationHistory);
      
      let responseText = response.answer;
      
      if (response.sources && response.sources.length > 0) {
        responseText += '\n\n📚 Sources:\n';
        response.sources.forEach((source, idx) => {
          responseText += `\n${idx + 1}. ${source.source} (${source.category})`;
        });
      }

      const aiResponse = {
        from: 'ai',
        text: responseText,
        sources: response.sources,
        model: response.model,
        timestamp: new Date()
      };
      
      setMessages(prev => [...prev, aiResponse]);
      setIsTyping(false);

      addActivity(`Received RAG response using ${response.model}`, 'Chat');
      
    } catch (error) {
      console.error('Error getting AI response:', error);
      
      const errorResponse = {
        from: 'ai',
        text: `⚠️ I apologize, but I encountered an error processing your request. ${
          ragStatus.configured 
            ? 'Please try again or rephrase your question.' 
            : 'The system is running in limited mode without Gemini configuration. Please check the .env file and ensure GEMINI_API_KEY is set.'
        }`,
        timestamp: new Date()
      };
      
      setMessages(prev => [...prev, errorResponse]);
      setIsTyping(false);
      
      addActivity('Chat error: ' + error.message, 'System');
    }
  };

  const handleQuickQuestion = (question) => {
    setInput(question);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleClearHistory = () => {
    if (window.confirm('Are you sure you want to clear all chat history? This cannot be undone.')) {
      const welcomeMessage = {
        from: 'ai',
        text: '🚁 Welcome to RAG-Powered Drone Intelligence AI Chat! I have access to comprehensive knowledge about Indian drone regulations, use cases, technical specifications, and business opportunities. Ask me anything!',
        timestamp: new Date()
      };
      setMessages([welcomeMessage]);
      localStorage.removeItem('drone-chat-history');
      addActivity('Chat history cleared', 'Chat');
    }
  };

  const handleExportConversation = () => {
    try {
      let exportText = '='.repeat(60) + '\n';
      exportText += 'DRONE INTELLIGENCE CHAT EXPORT\n';
      exportText += `Export Date: ${new Date().toLocaleString()}\n`;
      exportText += `Total Messages: ${messages.length}\n`;
      exportText += '='.repeat(60) + '\n\n';

      messages.forEach((msg, index) => {
        const sender = msg.from === 'ai' ? 'AI Assistant' : 'You';
        const time = new Date(msg.timestamp).toLocaleString();
        exportText += `[${sender}] - ${time}\n`;
        exportText += `${msg.text}\n`;
        if (msg.sources && msg.sources.length > 0) {
          exportText += '\nSources:\n';
          msg.sources.forEach((source, idx) => {
            exportText += `  ${idx + 1}. ${source.source} (${source.category})\n`;
          });
        }
        exportText += '\n' + '-'.repeat(60) + '\n\n';
      });

      const blob = new Blob([exportText], { type: 'text/plain' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `drone-chat-export-${new Date().toISOString().slice(0,10)}.txt`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);

      addActivity('Chat conversation exported', 'Chat');
    } catch (error) {
      console.error('Error exporting conversation:', error);
      alert('Failed to export conversation');
    }
  };

  const handleExportJSON = () => {
    try {
      const exportData = {
        exportDate: new Date().toISOString(),
        totalMessages: messages.length,
        ragStatus: ragStatus,
        messages: messages
      };

      const blob = new Blob([JSON.stringify(exportData, null, 2)], { type: 'application/json' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `drone-chat-backup-${new Date().toISOString().slice(0,10)}.json`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);

      addActivity('Chat backup exported (JSON)', 'Chat');
    } catch (error) {
      console.error('Error exporting JSON:', error);
      alert('Failed to export JSON');
    }
  };

  return (
    <div className="chat-page">
      <div className="container">
        <div className="chat-header fade-in">
          <div>
            <h1 className="page-title">AI Chat Assistant</h1>
            <p className="page-subtitle">Your intelligent guide to drone regulations and insights</p>
          </div>
          <div className="rag-status">
            <div className={`status-indicator ${ragStatus.configured ? 'active' : 'limited'}`}>
              <span className="status-dot"></span>
              <span className="status-text">
                {ragStatus.configured ? '✨ RAG Enhanced' : '⚠️ Limited Mode'}
              </span>
            </div>
            <div className="status-details" title="Chat works via HTTP API - independent of WebSocket live stats">
              {ragStatus.docs > 0 ? (
                <span>📚 {ragStatus.docs} documents loaded</span>
              ) : (
                <span>⏳ Loading knowledge base...</span>
              )}
            </div>
          </div>
        </div>

        <div className="chat-layout">
          
          <GlassCard className="chat-container">
            <div className="messages-container">
              {messages.map((msg, index) => (
                <div key={index} className={`message ${msg.from} fade-in`}>
                  <div className="message-avatar">
                    {msg.from === 'ai' ? <Icons.Bot size={20} /> : <Icons.User size={20} />}
                  </div>
                  <div className="message-content glass-card">
                    <div className="message-text">{msg.text}</div>
                    <div className="message-time">
                      {msg.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </div>
                  </div>
                </div>
              ))}
              {isTyping && (
                <div className="message ai fade-in">
                  <div className="message-avatar"><Icons.Bot size={20} /></div>
                  <div className="message-content glass-card">
                    <div className="typing-status">Thinking...</div>
                    <div className="typing-indicator">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </div>
                </div>
              )}
              {userIsTyping && (
                <div className="message user fade-in">
                  <div className="message-content glass-card">
                    <div className="typing-status">Typing...</div>
                    <div className="typing-indicator">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </div>
                  <div className="message-avatar"><Icons.User size={20} /></div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>

            
            <div className="chat-input-area">
              <textarea
                className="chat-input glass-input"
                placeholder="Type your question..."
                value={input}
                onChange={(e) => {
                  setInput(e.target.value);
                  setUserIsTyping(e.target.value.length > 0);
                  
                  if (typingTimeoutRef.current) {
                    clearTimeout(typingTimeoutRef.current);
                  }
                  
                  typingTimeoutRef.current = setTimeout(() => {
                    setUserIsTyping(false);
                  }, 1000);
                }}
                onKeyPress={handleKeyPress}
                rows={2}
              />
              <button className="send-button" onClick={handleSend}>
                <Icons.Send size={20} />
              </button>
            </div>
          </GlassCard>

          
          <div className="chat-sidebar">
            <GlassCard className="quick-questions-card">
              <h3 className="sidebar-title">Quick Questions</h3>
              <div className="quick-questions">
                {quickQuestions.map((q, index) => (
                  <button
                    key={index}
                    className="quick-question-btn"
                    onClick={() => handleQuickQuestion(q)}
                  >
                    {q}
                  </button>
                ))}
              </div>
            </GlassCard>

            <GlassCard className="chat-actions-card" style={{marginTop: '16px'}}>
              <h3 className="sidebar-title">Conversation</h3>
              <div style={{display: 'flex', flexDirection: 'column', gap: '10px'}}>
                <ActionButton
                  variant="primary"
                  onClick={handleExportConversation}
                  style={{width: '100%', fontSize: '14px'}}
                >
                  <Icons.FileText size={16} style={{marginRight: '8px'}} />
                  Export as Text
                </ActionButton>
                <ActionButton
                  variant="secondary"
                  onClick={handleExportJSON}
                  style={{width: '100%', fontSize: '14px'}}
                >
                  <Icons.BookOpen size={16} style={{marginRight: '8px'}} />
                  Export as JSON
                </ActionButton>
                <ActionButton
                  variant="danger"
                  onClick={handleClearHistory}
                  style={{width: '100%', fontSize: '14px'}}
                >
                  <Icons.X size={16} style={{marginRight: '8px'}} />
                  Clear History
                </ActionButton>
              </div>
              <div style={{marginTop: '12px', padding: '10px', background: 'rgba(59, 130, 246, 0.1)', borderRadius: '8px', fontSize: '12px', color: 'rgba(255,255,255,0.7)'}}>
                💾 {messages.length} messages saved locally
              </div>
            </GlassCard>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatPage;
