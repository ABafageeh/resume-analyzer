import re
import os
from typing import List, Dict
from PyPDF2 import PdfReader
from docx import Document

class ResumeReader:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.text = ""

    def read(self) -> str:
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"File not found: {self.filepath}")
        if self.filepath.endswith('.pdf'):
            self.text = self._read_pdf()
        elif self.filepath.endswith('.docx'):
            self.text = self._read_docx()
        else:
            raise ValueError("Unsupported file format. Use PDF or DOCX.")
        return self.text

    def _read_pdf(self) -> str:
        try:
            reader = PdfReader(self.filepath)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise IOError(f"Error reading PDF: {e}")

    def _read_docx(self) -> str:
        try:
            doc = Document(self.filepath)
            text = "\n".join([para.text for para in doc.paragraphs])
            return text
        except Exception as e:
            raise IOError(f"Error reading DOCX: {e}")

    def extract_info(self) -> Dict[str, str or List[str]]:
        if not self.text:
            self.read()
        name = self._extract_name()
        email = self._extract_email()
        skills = self._extract_skills()
        return {"name": name, "email": email, "skills": skills}

    def _extract_name(self) -> str:
        # Simple heuristic: first line is usually the name
        lines = self.text.strip().split('\n')
        return lines[0] if lines else "Unknown"

    def _extract_email(self) -> str:
        match = re.search(r"[\w\.-]+@[\w\.-]+", self.text)
        return match.group(0) if match else "Not found"

    def _extract_skills(self) -> List[str]:
        # Example: look for a 'Skills' section and extract comma/line separated skills
        skills_section = re.search(r"Skills[:\s\n]+([\w\s,\-]+)", self.text, re.IGNORECASE)
        if skills_section:
            skills_text = skills_section.group(1)
            skills = [skill.strip() for skill in re.split(r",|\n|\-", skills_text) if skill.strip()]
            return skills
        return [] 