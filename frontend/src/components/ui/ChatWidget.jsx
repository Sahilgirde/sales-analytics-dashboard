import React, { useState, useRef, useEffect } from "react";
import { sendChatQuery } from "../../services/api";

export default function ChatWidget({ datasetId }) {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { text: "System Online. Query data using natural language.", isBot: true }
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim() || !datasetId) return;

    const userMsg = input.trim();
    setMessages((prev) => [...prev, { text: userMsg, isBot: false }]);
    setInput("");
    setIsLoading(true);

    try {
      const response = await sendChatQuery(datasetId, userMsg);
      setMessages((prev) => [...prev, { text: response.answer, isBot: true }]);
    } catch (err) {
      setMessages((prev) => [...prev, { text: "ERR: Connection to analysis engine failed.", isBot: true }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="fixed bottom-4 right-4 z-50 flex flex-col items-end font-mono">
      
      {/* Chat Window */}
      {isOpen && (
        <div className="w-80 h-96 bg-[#121212] border border-[#333] shadow-2xl mb-2 flex flex-col overflow-hidden animate-fade-in origin-bottom-right transition-all">
          <div className="bg-[#1a1a1a] border-b border-[#333] px-3 py-2 flex items-center justify-between">
            <span className="text-[#ccc] font-bold text-xs uppercase tracking-wider flex items-center gap-2">
              <span className="text-[#3b82f6]">▶</span> Query Terminal
            </span>
            <button onClick={() => setIsOpen(false)} className="text-[#666] hover:text-white transition-colors text-lg leading-none">
              ×
            </button>
          </div>
          
          <div className="flex-1 p-3 overflow-y-auto custom-scrollbar flex flex-col gap-2 bg-[#0f0f0f]">
            {messages.map((msg, idx) => (
              <div key={idx} className={`max-w-[90%] px-2 py-1.5 text-xs border ${msg.isBot ? "bg-[#1a1a1a] border-[#333] text-[#aaa] self-start" : "bg-[#222] border-[#444] text-[#ddd] self-end"}`}>
                {msg.isBot && <span className="text-[#3b82f6] mr-2">&gt;</span>}
                {msg.text}
              </div>
            ))}
            {isLoading && (
              <div className="bg-[#1a1a1a] border border-[#333] text-[#aaa] self-start px-2 py-1.5 text-xs flex items-center gap-2">
                <span className="text-[#3b82f6]">&gt;</span>
                <span className="animate-pulse">Processing...</span>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
          
          <form onSubmit={handleSend} className="p-2 bg-[#1a1a1a] border-t border-[#333] flex items-center gap-2">
            <span className="text-[#3b82f6] text-xs font-bold pl-1">&gt;</span>
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask a question..."
              className="flex-1 bg-transparent border-none px-2 py-1 text-xs text-[#ccc] placeholder-[#555] focus:outline-none focus:ring-0"
            />
            <button
              type="submit"
              disabled={isLoading || !input.trim()}
              className="px-3 py-1 bg-[#222] border border-[#444] hover:bg-[#333] text-[#ccc] text-xs transition-colors disabled:opacity-50"
            >
              EXEC
            </button>
          </form>
        </div>
      )}

      {/* Floating Button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className={`w-12 h-12 flex items-center justify-center text-lg text-[#ccc] transition-all duration-300 z-50 border ${isOpen ? 'bg-[#121212] border-[#333]' : 'bg-[#1a1a1a] border-[#444] hover:bg-[#222] hover:border-[#555] shadow-lg'}`}
      >
        {isOpen ? '↓' : '⌨'}
      </button>
    </div>
  );
}
