import sys
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from io import BytesIO
from app.llm.base_llm_client import BaseLLMClient
from app.llm.llm_factory import get_llm_client
from app.llm.llm_enrichment_service import LLMEnrichmentService
from app.pdf_parser.parser import PdfParser
from app.services.template_service import TemplateService

import os


def main(pdf_bytes: bytes):
    parser = PdfParser(pdf_bytes=pdf_bytes)
    llm_client = get_llm_client(llm_client="openai", api_key=os.getenv("OPEN_AI_API_KEY"))
    service = TemplateService(parser=parser)
    result = service.analyze_template()
   
    enrichment_service = LLMEnrichmentService(llm_client=llm_client)
    enriched_result = enrichment_service.enrich(document=result)

    # print("=== TEMPLATE ANALYSIS RESULT ===")
    # print(f"Pages: {result['page_count']}")

    # for page in result["pages"]:
    #     print(f"\nPage {page['page_index']} ({page['width']} x {page['height']})")
    #     print(f"Elements: {len(page['elements'])}")

    #     for el in page["elements"][:5]:  # preview
    #         print(el)

if __name__ == "__main__":
    if len(sys.argv)<2:
        print("Usage: python -m app.main <pdf_path>")
        sys.exit(1)
    pdf_path = sys.argv[1]
    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()

    main(pdf_bytes=pdf_bytes)
