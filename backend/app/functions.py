import enum
from livekit.agents import llm
from app.db import db

@llm.function_tool(description="Get a list of all available appointment slots")
async def get_available_slots() -> str:
    slots = db.get_available_slots()
    if not slots:
        return "No slots available."
    return "Available slots: " + ", ".join(slots)

@llm.function_tool(description="Book an appointment slot for a user")
async def book_slot(
    slot_time: str,
    user_name: str,
    user_phone: str,
) -> str:
    """Book an appointment slot.

    Args:
        slot_time: The time of the slot to book (YYYY-MM-DD HH:MM).
        user_name: The name of the user.
        user_phone: The phone number of the user.
    """
    booking_id = db.book_slot(slot_time, user_name, user_phone)
    if booking_id:
        return f"Successfully booked slot {slot_time} for {user_name}. Booking ID: {booking_id}"
    return f"Failed to book slot {slot_time}. It might be invalid or already taken."

@llm.function_tool(description="Update an existing appointment to a new time")
async def update_slot(
    old_slot_time: str,
    new_slot_time: str,
    user_name: str,
) -> str:
    """Update an existing appointment.

    Args:
        old_slot_time: The current slot time (YYYY-MM-DD HH:MM).
        new_slot_time: The new desired slot time (YYYY-MM-DD HH:MM).
        user_name: The name of the user.
    """
    success = db.update_booking(old_slot_time, new_slot_time, user_name)
    if success:
        return f"Successfully moved appointment from {old_slot_time} to {new_slot_time}."
    return "Failed to update appointment. Check if the old booking exists and the new slot is available."

@llm.function_tool(description="Cancel/Delete an existing appointment")
async def delete_slot(
    slot_time: str,
    user_name: str,
) -> str:
    """Delete an existing appointment.

    Args:
        slot_time: The time of the slot to cancel (YYYY-MM-DD HH:MM).
        user_name: The name of the user.
    """
    success = db.delete_booking(slot_time, user_name)
    if success:
        return f"Successfully cancelled appointment at {slot_time} for {user_name}."
    return "Failed to cancel appointment. Booking not found."
