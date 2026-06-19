import { useState } from "react";
import axios from "axios";
import "./App.css";

const API_URL =
  "https://research-ai-backend.onrender.com";

function App() {
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!query.trim()) return;

    const userQuery = query;

    setMessages((prev) => [
      ...prev,
      {
        type: "user",
        text: userQuery,
      },
    ]);

    setQuery("");
    setLoading(true);

    try {
      const response = await axios.get(
        `${API_URL}/research`,
        {
          params: {
            query: userQuery,
          },
        }
      );

      const data = response.data;

      setMessages((prev) => [
        ...prev,
        {
          type: "ai",
          overview:
            data.overview ||
            "No overview available",
          details: data.details || [],
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      console.error("Backend Error:", error);

      setMessages((prev) => [
        ...prev,
        {
          type: "ai",
          overview:
            "Unable to connect to backend",
          details: [
            error?.message ||
              "Unknown error occurred",
          ],
          sources: [],
        },
      ]);
    }

    setLoading(false);
  };

  const clearChat = () => {
    setMessages([]);
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") {
      handleSend();
    }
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
          <p>Powered by Web Research</p>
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
              Search • Analyze • Summarize •
              Discover
            </p>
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
                    {msg.details.map(
                      (detail, i) => (
                        <li key={i}>
                          {detail}
                        </li>
                      )
                    )}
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
