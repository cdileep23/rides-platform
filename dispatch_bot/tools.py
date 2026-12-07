import os

import httpx

TOOLS_API_URL = os.getenv("TOOLS_API_URL", "http://localhost:8080")


def lookup_ride(booking_ref: str) -> dict:
    """Look up a booked ride by its reference."""
    return httpx.post(f"{TOOLS_API_URL}/get_booking", json={"booking_ref": booking_ref}).json()


def reassign_driver(booking_ref: str) -> dict:
    """Ask dispatch for a different driver on a booked ride."""
    return httpx.post(f"{TOOLS_API_URL}/reassign", json={"booking_ref": booking_ref}).json()
