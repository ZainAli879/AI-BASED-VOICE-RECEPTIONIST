import logging
from dotenv import load_dotenv
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, Agent, AgentSession
from livekit.plugins import deepgram, google, silero
from app.functions import get_available_slots, book_slot, update_slot, delete_slot

load_dotenv()
logger = logging.getLogger("voice-receptionist")

async def entrypoint(ctx: JobContext):
    logger.info(f"connecting to room {ctx.room.name}")

    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    # System instructions for the receptionist
    instructions = (
        "You are a helpful voice receptionist for a clinic. "
        "Your goal is to help users book, reschedule, or cancel appointments. "
        "You should always be polite and professional. "
        "Ask for the user's name and phone number before booking. "
        "When listing slots, only list a few relevant ones or ask for a preferred date. "
        "Keep your responses concise as this is a voice conversation."
    )

    agent = Agent(
        instructions=instructions,
        vad=silero.VAD.load(),
        stt=deepgram.STT(),
        llm=google.LLM(model="gemini-2.5-flash"),  # Using Gemini for LLM
        tts=deepgram.TTS(),  # Using Deepgram for TTS
        tools=[get_available_slots, book_slot, update_slot, delete_slot],
    )

    session = AgentSession(
        vad=agent.vad,
        stt=agent.stt,
        llm=agent.llm,
        tts=agent.tts,
    )
    
    await session.start(agent, room=ctx.room)

    # Greet the user
    await session.say(
        "Hello! I am the clinic receptionist. How can I help you today?",
        allow_interruptions=True,
    )

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
