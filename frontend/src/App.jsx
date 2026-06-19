import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!query.trim()) return;

    const userMessage = {
      type: "user",
      text: query,
    };

    setMessages((prev) => [...prev, userMessage]);

    const currentQuery = query;
    setQuery("");
    setLoading(true);

    try {
      const response = await axios.get(
        `https://research-ai-backend.onrender.com/research?query=${encodeURIComponent(
          currentQuery
        )}`
      );

      const data = response.data;

      const aiMessage = {
        type: "ai",
        overview: data.overview || "No overview available",
        details: data.details || [],
        sources: data.sources || [],
      };

      setMessages((prev) => [...prev, aiMessage]);
    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          type: "ai",
          overview: "Unable to connect to backend.",
          details: ["Please check FastAPI server."],
          sources: [],
        },
      ]);
    }

    setLoading(false);
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") {
      handleSend();
    }
  };

  const clearChat = () => {
    setMessages([]);
  };

  return (
    <div className="app">

      <div className="sidebar">

        <div className="logo">
          🚀 Research AI
        </div>

        <button
          className="new-chat"
          onClick={clearChat}
        >
          + New Chat
        </button>

        <div className="sidebar-bottom">
          <p>Multi-Agent Research System</p>
          <p>Powered by Web Search</p>
        </div>

      </div>

      <div className="main">

        {messages.length === 0 && (
          <div className="hero">

            <div className="hero-badge">
              AI Powered Research Assistant
            </div>

            <h1>
              Research Beyond Search
            </h1>

            <p className="hero-subtitle">
              Search • Analyze • Summarize • Discover
            </p>

            <div className="hero-cards">

              <div className="mini-card">
                🔍 Real-Time Search
              </div>

              <div className="mini-card">
                📚 Deep Research
              </div>

              <div className="mini-card">
                🧠 AI Summaries
              </div>

              <div className="mini-card">
                🌐 Source Verification
              </div>

            </div>

          </div>
        )}

        <div className="chat-container">

          {messages.map((msg, index) => (

            <div key={index}>

              {msg.type === "user" ? (

                <div className="user-message">
                  {msg.text}
                </div>

              ) : (

                <div className="ai-message">

                  <div className="agent-title">
                    🤖 Research Agent
                  </div>

                  <h3>{msg.overview}</h3>

                  <ul>
                    {msg.details.map((detail, i) => (
                      <li key={i}>
                        {detail}
                      </li>
                    ))}
                  </ul>

                  {msg.sources.length > 0 && (
                    <div className="sources">

                      <h4>Sources</h4>

                      {msg.sources.map(
                        (source, i) => (
                          <a
                            key={i}
                            href={source}
                            target="_blank"
                            rel="noreferrer"
                          >
                            🌐 {source}
                          </a>
                        )
                      )}

                    </div>
                  )}

                </div>

              )}

            </div>

          ))}

          {loading && (
            <div className="loading">
              🔎 Researching...
            </div>
          )}

        </div>

        <div className="input-section">

          <input
            type="text"
            placeholder="Ask anything..."
            value={query}
            onChange={(e) =>
              setQuery(e.target.value)
            }
            onKeyDown={handleKeyDown}
          />

          <button onClick={handleSend}>
            Send
          </button>

        </div>

      </div>

    </div>
  );
}

export default App;
