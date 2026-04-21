from app.pdf_parser.parser import PdfParser

class TemplateService:
    def __init__(self, parser: PdfParser = None):
        self.parser = parser

    def analyze_template(self)-> dict:
        """
        Orchestrates the template analysis workflow.
        This is the SINGLE source of truth.
        """
        # 1/ Parse pdf
        # parser =PdfParser(pdf_bytes=pdf_bytes)
        self.parser.open()
        document = self.parser.parse()
        if document["page_count"] ==0:
            raise ValueError("Empty PDF")

        return document
