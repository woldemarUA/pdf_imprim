import pymupdf



class PdfParser:
    # def __init__(self, pdf_path: str):
    def __init__(self, pdf_bytes: bytes):
        self.pdf_bytes = pdf_bytes
        self.doc = None

    def open(self):
        self.doc = pymupdf.open(stream=self.pdf_bytes, filetype="pdf")
        return self
    
    def parse(self) -> dict:
        if self.doc is None:
            raise RuntimeError("PDF not opened. Call open() first.")
        document_obj = {
            "metadata": self.doc.metadata,
            "page_count": len(self.doc),
            "pages": []
        }

        for page_index, page in enumerate(self.doc):
            page_dict = page.get_text("dict")

            page_obj = {
                "page_index": page_index,
                "width": page.rect.width,
                "height": page.rect.height,
                "elements": []
            }

            element_counter = 0
            for block in page_dict["blocks"]:
                block_type = block["type"]

                if block_type == 0:  # TEXT
                    for line in block["lines"]:
                        for span in line["spans"]:
                            element_counter += 1
                            page_obj["elements"].append({
                                "id": f"p{page_index}_e{element_counter}",
                                "type": "text",
                                "text": span["text"],
                                "font": span["font"],
                                "font_size": span["size"],
                                "bbox": span["bbox"],

                                # reserved for LLM
                                "semantic": None,
                                "role": None,
                                "field": None
                            })

                elif block_type == 1:  # IMAGE
                    element_counter += 1
                    page_obj["elements"].append({
                        "id": f"p{page_index}_e{element_counter}",
                        "type": "image",
                        "bbox": block["bbox"],
                        "semantic": None,
                        "role": None,
                        "field": None
                    })

                elif block_type == 2:  # DRAWING
                    element_counter += 1
                    page_obj["elements"].append({
                        "id": f"p{page_index}_e{element_counter}",
                        "type": "drawing",
                        "bbox": block["bbox"],
                        "semantic": None,
                        "role": None,
                        "field": None
                    })

            document_obj["pages"].append(page_obj)

        return document_obj


