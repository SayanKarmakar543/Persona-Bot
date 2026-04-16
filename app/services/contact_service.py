from app.core.config import settings


class ContactService:
    """Service for providing contact information.
    
    Returns contact details (email, LinkedIn, GitHub) from application settings.
    """

    @classmethod
    def get_contact_info(cls) -> dict:
        """Get contact information for the persona owner.
        
        Returns:
            A dictionary containing:
                - email: Email address
                - linkedin: LinkedIn profile URL
                - github: GitHub profile URL
        """
        return {
            "email": settings.CONTACT_EMAIL,
            "linkedin": settings.CONTACT_LINKEDIN,
            "github": settings.CONTACT_GITHUB,
        }