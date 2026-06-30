import { useState } from 'react';
import './ChatInterface.css';
import ComparisonCard, { type ComparisonCardProps } from './ComparisonCard';
import ForecastChart, { type ForecastChartProps } from './ForecastChart';

type MessageType = 'user' | 'agent' | 'a2ui-comparison' | 'a2ui-forecast';

interface Message {
  id: number;
  type: MessageType;
  content?: string;
  props?: any;
}

const INITIAL_MESSAGES: Message[] = [
  { id: 1, type: 'agent', content: 'Welcome to EquiFlow! How can I assist you with your finances today?' }
];

const ChatInterface = () => {
  const [messages, setMessages] = useState<Message[]>(INITIAL_MESSAGES);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const sendMessageToApi = async (messageText: string) => {
    setIsLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: messageText }),
      });
      
      if (!response.ok) {
        throw new Error('Network response was not ok');
      }
      
      const data = await response.json();
      
      // If it's a comparison card, we need to inject the onSelect function
      if (data.type === 'a2ui-comparison' && data.props && data.props.options) {
        data.props.options = data.props.options.map((opt: any) => ({
          ...opt,
          onSelect: () => handleSelectOption(opt.title)
        }));
      }

      const apiMsg: Message = {
        id: Date.now(),
        type: data.type as MessageType,
        content: data.content,
        props: data.props
      };
      
      setMessages(prev => [...prev, apiMsg]);
    } catch (error) {
      console.error('Error communicating with API:', error);
      setMessages(prev => [...prev, { id: Date.now(), type: 'agent', content: 'Sorry, I encountered an error communicating with the server.' }]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSend = () => {
    if (!inputValue.trim() || isLoading) return;

    const newUserMsg: Message = { id: Date.now(), type: 'user', content: inputValue };
    setMessages(prev => [...prev, newUserMsg]);
    const textToSend = inputValue;
    setInputValue('');
    
    sendMessageToApi(textToSend);
  };

  const handleSelectOption = (optionTitle: string) => {
    const selMsg: Message = { id: Date.now(), type: 'user', content: `I'll go with ${optionTitle}.` };
    setMessages(prev => [...prev, selMsg]);
    
    sendMessageToApi(`I select ${optionTitle}`);
  };

  return (
    <div className="chat-interface glass-panel">
      <div className="chat-header">
        <h2 className="text-gradient">EquiFlow Orchestrator</h2>
        <span className="status-dot"></span>
      </div>
      
      <div className="chat-messages">
        {messages.map((msg) => (
          <div key={msg.id} className={`message-row ${msg.type}`}>
            {msg.type === 'user' && (
              <div className="message user-bubble animate-fade-in">{msg.content}</div>
            )}
            
            {msg.type === 'agent' && (
              <div className="message agent-bubble animate-fade-in">{msg.content}</div>
            )}
            
            {msg.type === 'a2ui-comparison' && (
              <div className="animate-fade-in" style={{ width: '100%' }}>
                {msg.content && <p style={{ marginBottom: '1rem', color: 'var(--text-secondary)' }}>{msg.content}</p>}
                <ComparisonCard {...(msg.props as ComparisonCardProps)} />
              </div>
            )}
            
            {msg.type === 'a2ui-forecast' && (
              <div className="animate-fade-in" style={{ width: '100%' }}>
                {msg.content && <p style={{ marginBottom: '1rem', color: 'var(--text-secondary)' }}>{msg.content}</p>}
                <ForecastChart {...(msg.props as ForecastChartProps)} />
              </div>
            )}
          </div>
        ))}
        {isLoading && (
          <div className="message-row agent">
            <div className="message agent-bubble animate-fade-in">Thinking...</div>
          </div>
        )}
      </div>

      <div className="chat-input-area">
        <input 
          type="text" 
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Ask EquiFlow a question..."
          className="chat-input"
          disabled={isLoading}
        />
        <button className="btn btn-primary send-btn" onClick={handleSend} disabled={isLoading}>
          Send
        </button>
      </div>
    </div>
  );
};

export default ChatInterface;
