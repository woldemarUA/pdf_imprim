import pymupdf
document_obj = {}
doc = pymupdf.open("./docs/301040-Compo.pdf")
# for i, page in enumerate(doc, start=1):
#     print(f"\n--- Page {i}")
#     print(f'\nSize:{page.rect.width} x {page.rect.height} points')
for page in doc:
    page_dict = doc[0].get_text("dict")
    # dict_keys(['width', 'height', 'blocks'])
    # print(page_dict['height']/page_dict['width'])
    # print(f"Number of blocks on page 1: {len(page_dict['blocks'])}")
    # print(doc.get_xml_metadata())
    for block in page_dict["blocks"]:
        block_type = block["type"] # 0=text, 1=image, 2=drawing
        bbox = block["bbox"]
        # print(block.keys())
        if block_type==0:
            for line in block["lines"]:
                for span in line["spans"]:
                    print(f"Text: {span["text"]}\nFont: {span["font"]}\nBbox: {span["bbox"]}")
                    print("----*******----***---")
        if block_type ==1:
            print(f"Image block bbox : {block["bbox"]}")

metadata = doc.metadata
print("Doc metadata : ")

for k,v in metadata.items():
    print(f"{k} : {v}")

    



