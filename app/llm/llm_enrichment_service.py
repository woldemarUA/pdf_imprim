# llm_enrichment_service.py
from app.llm.base_llm_client import BaseLLMClient

class LLMEnrichmentService:
    def __init__(self, llm_client: BaseLLMClient):
        """
        LLM enrichment service that uses an injected LLM client.
        
        Args:
            llm_client (BaseLLMClient): Concrete LLM client instance.
        """
        self.llm_client = llm_client

    def enrich(self, document: dict) -> dict:
        """
        Enrich the parsed document with semantic data from the LLM.
        
        Args:
            document (dict): Parsed document dictionary.
        
        Returns:
            dict: Document enriched with semantic info.
        """
        texts = self._extract_text(document)
        prompt = self._build_prompt(texts)
        print(prompt)  # Debug: print the prompt being sent to the LLM
        # llm_output = self.llm_client.generate(prompt)
        # enriched_doc = self._parse_and_apply_response(document, llm_output)
        # return enriched_doc

    def _extract_text(self, document: dict) -> list[str]:
        texts = []
        for page in document.get("pages", []):
            for element in page.get("elements", []):
                if element.get("type") == "text" and element.get("text"):
                    texts.append(element["text"])
        return texts

    def _build_prompt(self, document: dict) -> str:
        lines = []

        for page in document["pages"]:
            for el in page["elements"]:
                if el["type"] == "text" and el["text"].strip():
                    lines.append(f"[{el['id']}] {el['text']}")

        content = "\n".join(lines)

        prompt = f"""
    You are analyzing a blank French civil status form.

    Each line starts with an element ID in square brackets.

    Your task:
    - Identify labels, placeholders, titles, and metadata
    - Assign:
    - semantic: label | value_placeholder | title | static_text
    - role: field_label | field_value | section_title | metadata
    - field: a normalized field name (snake_case) or null

    Return ONLY valid JSON in this exact format:

    {{
    "element_id": {{
        "semantic": "...",
        "role": "...",
        "field": "..."
    }}
    }}

    If an element is not relevant, omit it.

    CONTENT:
    {content}
    """
        return prompt

    def _parse_and_apply_response(self, document: dict, llm_output: str) -> dict:
        # TODO: parse JSON response and update elements with semantic info
        # For now, return document unchanged
        return document
