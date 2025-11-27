import { useState } from 'react';
import {
  LiveKitRoom,
  RoomAudioRenderer,
  ControlBar,
} from '@livekit/components-react';
import '@livekit/components-styles';

function App() {
  const [token, setToken] = useState("");
  const [url, setUrl] = useState("");
  const [connected, setConnected] = useState(false);
  const [loading, setLoading] = useState(false);

  const startCall = async () => {
    setLoading(true);
    try {
      const response = await fetch("http://localhost:8000/token");
      const data = await response.json();
      setToken(data.token);
      setUrl(data.url);
      setConnected(true);
    } catch (e) {
      console.error("Failed to get token:", e);
      alert("Failed to connect to backend. Is it running on port 8000?");
    } finally {
      setLoading(false);
    }
  };

  if (!connected) {
    return (
      <div className="container">
        <div className="welcome-card">
          <div className="icon-wrapper">
            <svg className="phone-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path>
            </svg>
          </div>
          <h1 className="title">Clinic Voice Receptionist</h1>
          <p className="subtitle">AI-powered assistant to help you book, reschedule, or cancel appointments</p>
          <div className="features">
            <div className="feature">
              <span className="feature-icon">📅</span>
              <span>Book Appointments</span>
            </div>
            <div className="feature">
              <span className="feature-icon">🔄</span>
              <span>Reschedule Slots</span>
            </div>
            <div className="feature">
              <span className="feature-icon">❌</span>
              <span>Cancel Bookings</span>
            </div>
          </div>
          <button 
            className="start-button" 
            onClick={startCall}
            disabled={loading}
          >
            {loading ? (
              <span className="loading-spinner"></span>
            ) : (
              <>
                <svg className="button-icon" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3z"></path>
                  <path d="M17 11c0 2.76-2.24 5-5 5s-5-2.24-5-5H5c0 3.53 2.61 6.43 6 6.92V21h2v-3.08c3.39-.49 6-3.39 6-6.92h-2z"></path>
                </svg>
                Start Voice Call
              </>
            )}
          </button>
          <p className="info-text">Click the button above to connect with our AI receptionist</p>
        </div>
      </div>
    );
  }

  return (
    <LiveKitRoom
      video={false}
      audio={true}
      token={token}
      serverUrl={url}
      data-lk-theme="default"
      style={{ height: '100vh' }}
      onDisconnected={() => setConnected(false)}
    >
      <div className="call-container">
        <div className="call-header">
          <div className="pulse-indicator">
            <div className="pulse-ring"></div>
            <div className="pulse-ring delay-1"></div>
            <div className="pulse-ring delay-2"></div>
            <div className="pulse-dot"></div>
          </div>
          <div className="call-info">
            <h1 className="call-title">Connected</h1>
            <p className="call-subtitle">Speak naturally to book your appointment</p>
          </div>
        </div>
        <div className="suggestions">
          <p className="suggestions-title">Try saying:</p>
          <div className="suggestion-chips">
            <span className="chip">"What slots are available?"</span>
            <span className="chip">"Book an appointment for 9 AM"</span>
            <span className="chip">"Cancel my booking"</span>
          </div>
        </div>
        <RoomAudioRenderer />
        <div className="controls-wrapper">
          <ControlBar />
        </div>
      </div>
    </LiveKitRoom>
  );
}

export default App;
