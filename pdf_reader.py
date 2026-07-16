from pypdf import PdfReader
from openai import OpenAI
# from dotenv import load_dotenv

class ResumeFormatter:
    def __init__(self, resume_path):
        # load_dotenv(override=True)
        self.reader = PdfReader(resume_path)
        self.client = OpenAI(
            base_url='http://localhost:11434/v1',
            api_key='dummy'
        )
        self.model = 'llama3.2'


    def _read_resume(self):
        # reader = PdfReader("FARHAN_NOMANI_Resume.pdf")
        resume = ""
        for page in self.reader.pages:
            text = page.extract_text()
            if text:
                resume += text
        return resume

    def write_formatted_resume(self):
        messages = [
            {
                'role': 'system', 'content': """You read through the string extracted from a given resume and 
        remove the formatting bits and figure out the email, phone numbers 
        or other information and return a plaintext string capturing all the 
        information. Do not summarize or remove any details."""
            },
            {
                'role': 'system', 'content': self._read_resume()
            }
        ]

        result = self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )

        with open('formatted_resume.txt', 'w') as fd:
            fd.write(result.choices[0].message.content)

if __name__ == '__main__':
    rf = ResumeFormatter('FARHAN_NOMANI_Resume.pdf')
    rf.write_formatted_resume()
