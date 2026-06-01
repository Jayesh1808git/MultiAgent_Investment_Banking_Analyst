from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


class ChunkService:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=400,
            chunk_overlap=80
        )

    def create_chunks(self, pages):

        chunks = []

        for page_data in pages:

            page_number = page_data["page"]

            # -----------------------------
            # NORMAL TEXT CHUNKS
            # -----------------------------

            text_chunks = self.splitter.split_text(
                page_data["text"]
            )

            for idx, chunk in enumerate(text_chunks):

                semantic_chunk = (
                    f"Document Text\n"
                    f"Page Number: {page_number}\n"
                    f"Content:\n{chunk}"
                )

                chunks.append({

                    "type": "text",

                    "chunk_id":
                    f"text_{page_number}_{idx}",

                    "page": page_number,

                    "table_title": None,

                    "row_name": None,

                    "text": semantic_chunk
                })

            # -----------------------------
            # TABLE CHUNKS
            # -----------------------------

            for table_chunk in page_data["tables"]:

                semantic_table_chunk = (
                    f"Financial Table Data\n"
                    f"Table Title: "
                    f"{table_chunk['table_title']}\n"
                    f"Page Number: "
                    f"{table_chunk['page']}\n"
                    f"Content:\n"
                    f"{table_chunk['text']}"
                )

                chunks.append({

                    "type": "table_row",

                    "chunk_id":
                    f"{table_chunk['table_title']}_"
                    f"{table_chunk['row_name']}",

                    "page": table_chunk["page"],

                    "table_title":
                    table_chunk["table_title"],

                    "row_name":
                    table_chunk["row_name"],

                    "text": semantic_table_chunk
                })

        return chunks