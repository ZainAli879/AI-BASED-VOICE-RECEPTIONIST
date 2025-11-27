from datetime import datetime, timedelta
from typing import List, Dict, Optional

class BookingDB:
    def __init__(self):
        # Initialize with some dummy slots for today and tomorrow
        self.slots: Dict[str, bool] = {}  # "YYYY-MM-DD HH:MM" -> is_booked
        self.bookings: Dict[str, Dict] = {} # booking_id -> booking_info
        self._init_slots()

    def _init_slots(self):
        now = datetime.now()
        # Create slots for the next 3 days, 9 AM to 5 PM
        for day in range(3):
            current_date = now + timedelta(days=day)
            start_time = current_date.replace(hour=9, minute=0, second=0, microsecond=0)
            end_time = current_date.replace(hour=17, minute=0, second=0, microsecond=0)
            
            current_slot = start_time
            while current_slot < end_time:
                slot_str = current_slot.strftime("%Y-%m-%d %H:%M")
                self.slots[slot_str] = False # False means available
                current_slot += timedelta(hours=1)

    def get_available_slots(self) -> List[str]:
        return [slot for slot, booked in self.slots.items() if not booked]

    def book_slot(self, slot_time: str, user_name: str, user_phone: str) -> Optional[str]:
        if slot_time not in self.slots:
            return None # Slot doesn't exist
        if self.slots[slot_time]:
            return None # Already booked
        
        booking_id = f"{user_name}-{slot_time}"
        self.slots[slot_time] = True
        self.bookings[booking_id] = {
            "id": booking_id,
            "slot": slot_time,
            "user_name": user_name,
            "user_phone": user_phone
        }
        return booking_id

    def update_booking(self, old_slot_time: str, new_slot_time: str, user_name: str) -> bool:
        # Find booking
        booking_id = f"{user_name}-{old_slot_time}"
        if booking_id not in self.bookings:
            return False
        
        # Check if new slot is available
        if new_slot_time not in self.slots or self.slots[new_slot_time]:
            return False
        
        # Release old slot
        self.slots[old_slot_time] = False
        
        # Book new slot
        self.slots[new_slot_time] = True
        
        # Update booking record
        booking = self.bookings.pop(booking_id)
        booking["slot"] = new_slot_time
        new_booking_id = f"{user_name}-{new_slot_time}"
        booking["id"] = new_booking_id
        self.bookings[new_booking_id] = booking
        
        return True

    def delete_booking(self, slot_time: str, user_name: str) -> bool:
        booking_id = f"{user_name}-{slot_time}"
        if booking_id not in self.bookings:
            return False
        
        self.slots[slot_time] = False
        del self.bookings[booking_id]
        return True

# Global instance
db = BookingDB()
