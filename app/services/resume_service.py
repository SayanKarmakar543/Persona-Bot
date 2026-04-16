from app.services.file_service import FileService
from app.core.constants import RESUME_SUMMARY_MAX_LENGTH


class ResumeService:
    """Service for loading and processing resume data.
    
    Provides methods to retrieve the full resume text or a truncated summary.
    """
    
    RESUME_PATH = "data/Sayan-Resume.pdf"

    @classmethod
    def get_resume_text(cls) -> str:
        """Get the full text content of the resume.
        
        Returns:
            The complete resume text extracted from the PDF.
            
        Raises:
            FileNotFoundError: If the resume PDF is not found.
            RuntimeError: If there's an error reading the PDF.
        """
        return FileService.read_pdf(cls.RESUME_PATH)

    @classmethod
    def get_resume_summary(cls) -> str:
        """Get a truncated summary of the resume.
        
        Returns the first N characters of the resume, where N is defined by
        RESUME_SUMMARY_MAX_LENGTH constant.
        
        Returns:
            A truncated version of the resume text.
            
        Raises:
            FileNotFoundError: If the resume PDF is not found.
            RuntimeError: If there's an error reading the PDF.
        """
        text = cls.get_resume_text()

        return text[:RESUME_SUMMARY_MAX_LENGTH]