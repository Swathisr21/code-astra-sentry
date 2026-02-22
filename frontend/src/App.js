import React, { useState, useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import "./App.css";

function App() {
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [showDropdown, setShowDropdown] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const dropdownRef = useRef(null);

  const toggleSidebar = () => setSidebarOpen(!sidebarOpen);

  const sendMessage = async () => {
  if (!input.trim()) return;

  const userMessage = { role: "user", content: input };
  setMessages(prev => [...prev, userMessage]);
  setInput("");

  try {
    const response = await fetch("http://127.0.0.1:8000/analyze/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ code: input })
    });

    const data = await response.json();

    const assistantMessage = {
      role: "assistant",
      content: `
Error Type: ${data.error_type || "None"}
Severity: ${data.severity}
Explanation: ${data.explanation}
Suggested Fix: ${data.suggested_fix || "None"}

Patched Code:
${data.patched_code || "No Fix Needed"}
      `
    };

    setMessages(prev => [...prev, assistantMessage]);

  } catch (error) {
    setMessages(prev => [
      ...prev,
      { role: "assistant", content: "⚠️ Backend server error." }
    ])
  }
};

  /* Auto close dropdown */
  useEffect(() => {
    const handleClickOutside = e => {
      if (dropdownRef.current && !dropdownRef.current.contains(e.target)) {
        setShowDropdown(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <div className="app">

      {/* Sidebar */}
      <motion.div
        animate={{ width: sidebarOpen ? 240 : 70 }}
        className="sidebar"
      >
        <div className="sidebar-header">
          {sidebarOpen && <h2>Code Astra Sentry</h2>}
          <button onClick={toggleSidebar}>☰</button>
        </div>

        <div className="sidebar-content">
          <div className="icon-item">
             {sidebarOpen && <span>New Chat</span>}
          </div>

          <div className="icon-item">
             {sidebarOpen && <span>History</span>}
          </div>

          <div className="icon-item">
             {sidebarOpen && <span>Projects</span>}
          </div>
        </div>

        <div className="sidebar-bottom">
          <div className="icon-item">
             {sidebarOpen && <span>Settings</span>}
          </div>
        </div>
      </motion.div>

      {/* Main */}
      <div className="main">

        {/* Topbar */}
        <div className="topbar">
          <div className="profile-section" ref={dropdownRef}>
            <div
              className="profile"
              onClick={() => setShowDropdown(!showDropdown)}
            >
              S
            </div>

            <AnimatePresence>
              {showDropdown && (
                <motion.div
                  initial={{ opacity: 0, y: -10 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -10 }}
                  className="dropdown"
                >
                  <div className="dropdown-item">Account</div>
                  <div className="dropdown-item logout">Logout</div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </div>

        {/* Chat Area */}
        <div className="chat-area">

  {messages.length === 0 && (
    <div className="center-welcome">
      <h1>How can I help you?</h1>
    </div>
  )}

  {messages.map((msg, index) => (
    <div
      key={index}
      className={
        msg.role === "user"
          ? "bubble user"
          : "bubble assistant"
      }
    >
      <pre>{msg.content}</pre>
    </div>
  ))}

</div>

        {/* Input */}
        <div className="input-area">
          <input
            value={input}
            onChange={e => setInput(e.target.value)}
            placeholder="Message Code Astra..."
            onKeyDown={e => e.key === "Enter" && sendMessage()}
          />
          <button onClick={sendMessage}>Send</button>
        </div>

      </div>
    </div>
  );
}

export default App;