# Voice Receptionist

This project implements a Voice Receptionist using LiveKit, Gemini, Deepgram, FastAPI, and React.

## Prerequisites

- Python 3.9+
- Node.js 16+
- LiveKit Cloud Project (or local instance)
- Deepgram API Key
- Google Gemini API Key

## Setup

### Backend

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   - Open `.env` and fill in your API keys.

5. Run the Token Server (FastAPI):
   ```bash
   python -m app.main
   ```

6. Run the Agent Worker (in a separate terminal):
   ```bash
   python -m app.agent dev
   ```

### Frontend

1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

4. Open the URL shown (usually `http://localhost:5173`) and click "Start Call".

## Features

- **Voice Interaction**: Talk to the receptionist naturally.
- **Booking**: Ask to book a slot.
- **Availability**: Ask for available slots.
- **Rescheduling**: Move an appointment.
- **Cancellation**: Cancel an appointment.
