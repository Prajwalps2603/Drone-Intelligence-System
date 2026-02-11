const API_BASE_URL = 'http://localhost:8000';


async function fetchWithTimeout(url, options = {}, timeout = 10000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal
    });
    clearTimeout(timeoutId);
    return response;
  } catch (error) {
    clearTimeout(timeoutId);
    throw error;
  }
}


export async function sendChatMessage(message, conversationHistory = []) {
  try {
    const response = await fetchWithTimeout(
      `${API_BASE_URL}/api/chat/message`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message,
          conversation_history: conversationHistory
        }),
      },
      90000 // 90 second timeout for chat (RAG with OpenAI can be slow)
    );

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Error sending chat message:', error);
    
    if (error.name === 'AbortError') {
      throw new Error('Request timed out. Please check if the backend server is running.');
    } else if (error.message.includes('Failed to fetch')) {
      throw new Error('Cannot connect to server. Please ensure the backend is running on http://localhost:8000');
    }
    
    throw error;
  }
}


export async function checkChatHealth() {
  try {
    const response = await fetchWithTimeout(
      `${API_BASE_URL}/api/chat/health`,
      {},
      5000 // 5 second timeout for health check
    );
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.warn('Chat health check failed:', error.message);
    return {
      status: 'offline',
      vector_db_docs: 0,
      openai_configured: false
    };
  }
}


export async function triggerDataIngestion() {
  try {
    const response = await fetchWithTimeout(
      `${API_BASE_URL}/api/chat/ingest`,
      {
        method: 'POST',
      },
      60000 // 60 second timeout for ingestion
    );

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Error triggering ingestion:', error);
    throw error;
  }
}
