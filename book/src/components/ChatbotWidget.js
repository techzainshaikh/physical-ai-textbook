import React, { useState, useRef, useEffect } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// The actual ChatbotWidget component
function ChatbotWidgetContent() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  // Toggle chatbot open/close
  const toggleChatbot = () => {
    setIsOpen(!isOpen);
  };

  // Scroll to bottom of messages
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Handle sending a message
  const handleSend = async () => {
    if (!inputValue.trim() || isLoading) return;

    // Add user message to chat
    const userMessage = { type: 'user', content: inputValue, timestamp: new Date() };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Call the backend API
      const response = await fetch('/api/chatbot/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: inputValue,
          userId: null, // In a real implementation, this would come from auth
          chapterId: null // In a real implementation, this could come from current chapter
        }),
      });

      if (response.ok) {
        const data = await response.json();
        const botMessage = { 
          type: 'bot', 
          content: data.answer, 
          sources: data.sources,
          confidence: data.confidence,
          timestamp: new Date() 
        };
        setMessages(prev => [...prev, botMessage]);
      } else {
        const errorData = await response.json();
        const errorMessage = { 
          type: 'bot', 
          content: `Error: ${errorData.detail || 'Failed to get response'}`, 
          timestamp: new Date() 
        };
        setMessages(prev => [...prev, errorMessage]);
      }
    } catch (error) {
      console.error('Error:', error);
      const errorMessage = { 
        type: 'bot', 
        content: 'Error: Failed to connect to the chatbot service', 
        timestamp: new Date() 
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  // Handle key press (Enter to send)
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  // Initial welcome message
  useEffect(() => {
    if (messages.length === 0 && isOpen) {
      setTimeout(() => {
        setMessages([{ 
          type: 'bot', 
          content: 'Hello! I\'m your Physical AI & Humanoid Robotics textbook assistant. Ask me anything about the content!', 
          timestamp: new Date() 
        }]);
      }, 500);
    }
  }, [isOpen, messages.length]);

  return (
    <div className="chatbot-container">
      {/* Chatbot toggle button */}
      {!isOpen && (
        <button 
          className="chatbot-toggle-button"
          onClick={toggleChatbot}
          aria-label="Open chatbot"
        >
          💬
        </button>
      )}

      {/* Chatbot window */}
      {isOpen && (
        <div className="chatbot-window">
          <div className="chatbot-header">
            <span>Textbook Assistant</span>
            <button 
              className="chatbot-close-button"
              onClick={toggleChatbot}
              aria-label="Close chatbot"
            >
              ×
            </button>
          </div>
          
          <div className="chatbot-messages">
            {messages.map((message, index) => (
              <div 
                key={index} 
                className={`message ${message.type}`}
              >
                <div className="message-content">
                  {message.content}
                  {message.sources && message.sources.length > 0 && (
                    <div className="message-sources">
                      <details>
                        <summary>Sources</summary>
                        <ul>
                          {message.sources.map((source, idx) => (
                            <li key={idx}>{JSON.stringify(source)}</li>
                          ))}
                        </ul>
                      </details>
                    </div>
                  )}
                </div>
              </div>
            ))}
            {isLoading && (
              <div className="message bot">
                <div className="message-content">
                  <em>Thinking...</em>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
          
          <div className="chatbot-input-area">
            <textarea
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask a question about the textbook..."
              disabled={isLoading}
              rows="2"
            />
            <button 
              onClick={handleSend} 
              disabled={!inputValue.trim() || isLoading}
              className="send-button"
            >
              Send
            </button>
          </div>
        </div>
      )}

      <style jsx>{`
        .chatbot-container {
          position: fixed;
          bottom: 20px;
          right: 20px;
          z-index: 1000;
        }

        .chatbot-toggle-button {
          width: 60px;
          height: 60px;
          border-radius: 50%;
          background-color: #4f8afb;
          color: white;
          border: none;
          font-size: 24px;
          cursor: pointer;
          box-shadow: 0 4px 8px rgba(0,0,0,0.2);
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .chatbot-window {
          width: 350px;
          height: 500px;
          display: flex;
          flex-direction: column;
          border: 1px solid #ddd;
          border-radius: 8px;
          overflow: hidden;
          box-shadow: 0 4px 12px rgba(0,0,0,0.15);
          background-color: white;
        }

        .chatbot-header {
          background-color: #4f8afb;
          color: white;
          padding: 12px 16px;
          display: flex;
          justify-content: space-between;
          align-items: center;
        }

        .chatbot-close-button {
          background: none;
          border: none;
          color: white;
          font-size: 20px;
          cursor: pointer;
          padding: 0;
          width: 24px;
          height: 24px;
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .chatbot-messages {
          flex: 1;
          overflow-y: auto;
          padding: 16px;
          display: flex;
          flex-direction: column;
          gap: 12px;
          background-color: #f9f9f9;
        }

        .message {
          max-width: 80%;
          padding: 8px 12px;
          border-radius: 18px;
          font-size: 14px;
          line-height: 1.4;
        }

        .message.user {
          align-self: flex-end;
          background-color: #4f8afb;
          color: white;
          border-bottom-right-radius: 4px;
        }

        .message.bot {
          align-self: flex-start;
          background-color: #e9ecef;
          color: #333;
          border-bottom-left-radius: 4px;
        }

        .message-content {
          word-wrap: break-word;
        }

        .message-sources {
          margin-top: 8px;
          font-size: 12px;
        }

        .message-sources ul {
          margin: 4px 0;
          padding-left: 16px;
        }

        .chatbot-input-area {
          padding: 12px;
          border-top: 1px solid #eee;
          background-color: white;
          display: flex;
          gap: 8px;
        }

        textarea {
          flex: 1;
          padding: 8px 12px;
          border: 1px solid #ddd;
          border-radius: 18px;
          resize: none;
          font-family: inherit;
          font-size: 14px;
        }

        .send-button {
          padding: 8px 16px;
          background-color: #4f8afb;
          color: white;
          border: none;
          border-radius: 18px;
          cursor: pointer;
          font-weight: 500;
        }

        .send-button:disabled {
          background-color: #cccccc;
          cursor: not-allowed;
        }
      `}</style>
    </div>
  );
}

// Wrapper to ensure this only runs in browser
export default function ChatbotWidget() {
  return (
    <BrowserOnly>
      {() => <ChatbotWidgetContent />}
    </BrowserOnly>
  );
}