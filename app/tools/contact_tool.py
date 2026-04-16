from agents import function_tool

from app.services.contact_service import ContactService


@function_tool
async def get_contact_information() -> dict:
    """Return contact information for the persona owner."""
    return ContactService.get_contact_info()
