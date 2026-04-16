from pathlib import Path
import pdfplumber
import logging

logger = logging.getLogger(__name__)


class FileService:
    """Service for reading files from the filesystem.
    
    Provides methods to read text files and PDF files with proper error handling.
    """

    @staticmethod
    def read_text(path: str) -> str:
        """Read a text file from the given path.
        
        Args:
            path: Path to the text file to read.
            
        Returns:
            The contents of the text file as a string.
            
        Raises:
            FileNotFoundError: If the file does not exist.
            RuntimeError: If there's an error reading the file.
        """
        try:
            file_path = Path(path)
            if not file_path.exists():
                raise FileNotFoundError(f"Text file not found: {path}")
            return file_path.read_text(encoding="utf-8")
        except FileNotFoundError:
            logger.error(f"File not found: {path}")
            raise
        except Exception as e:
            logger.error(f"Error reading text file {path}: {e}")
            raise RuntimeError(f"Failed to read text file: {path}") from e

    @staticmethod
    def read_pdf(path: str) -> str:
        """Read and extract text from a PDF file.
        
        Args:
            path: Path to the PDF file to read.
            
        Returns:
            The extracted text from all pages of the PDF.
            
        Raises:
            FileNotFoundError: If the PDF file does not exist.
            RuntimeError: If there's an error reading or parsing the PDF.
        """
        try:
            file_path = Path(path)
            if not file_path.exists():
                raise FileNotFoundError(f"PDF file not found: {path}")
            
            text = ""
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            
            if not text.strip():
                logger.warning(f"PDF file {path} appears to be empty or contains no extractable text")
            
            return text
        except FileNotFoundError:
            logger.error(f"PDF file not found: {path}")
            raise
        except Exception as e:
            logger.error(f"Error reading PDF file {path}: {e}")
            raise RuntimeError(f"Failed to read PDF file: {path}") from e