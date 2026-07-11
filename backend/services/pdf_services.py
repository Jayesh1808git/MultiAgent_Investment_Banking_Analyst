import fitz

from typing import List, Dict


class PDFService:


    @staticmethod
    def convert_table_to_universal_format(
        table,
        table_title="Unknown Table",
        page_number=None
    ):
        """
        Converts tables into semantic retrieval-friendly chunks.
        """

        if not table or len(table) < 2:
            return []

        headers = table[0]

        formatted_chunks = []

        for row_index, row in enumerate(table[1:]):

            try:

                row = [
                    str(cell).strip()
                    if cell is not None else ""
                    for cell in row
                ]

                # Skip empty rows
                if all(cell == "" for cell in row):
                    continue

                row_name = row[0]

                column_sentences = []

                for col_index in range(
                    1,
                    min(len(headers), len(row))
                ):

                    column_name = str(
                        headers[col_index]
                    ).strip()

                    cell_value = str(
                        row[col_index]
                    ).strip()

                    if cell_value == "":
                        continue

                    column_sentences.append(
                        f"{column_name} = {cell_value}"
                    )

                semantic_text = (
                    f"Table Title: {table_title}\n"
                    f"Page Number: {page_number}\n"
                    f"{row_name}: "
                    + ", ".join(column_sentences)
                )

                formatted_chunks.append({
                    "type": "table_row",
                    "table_title": table_title,
                    "page": page_number,
                    "row_name": row_name,
                    "text": semantic_text
                })

            except Exception as error:

                print(
                    f"Error processing row {row_index}: {error}"
                )

                continue

        return formatted_chunks

    @staticmethod
    def extract_content(pdf_path: str) -> List[Dict]:

        extracted_content = []

        document = fitz.open(pdf_path)

        for page_number in range(len(document)):

            page = document[page_number]

            text = page.get_text("text")

            tables_data = []

            tables = page.find_tables()

            for table_index, table in enumerate(tables):

                try:
                    table_data = table.extract()

                    table_title = (
                        f"Page_{page_number+1}_Table_{table_index}"
                    )

                    formatted_table_chunks = (
                        PDFService.convert_table_to_universal_format(
                            table=table_data,
                            table_title=table_title,
                            page_number=page_number + 1
                        )
                    )

                    tables_data.extend(
                        formatted_table_chunks
                    )

                except Exception as error:

                    print(
                        f"Table extraction error: {error}"
                    )

                    continue

            extracted_content.append({
                "page": page_number + 1,
                "text": text,
                "tables": tables_data
            })

        document.close()

        return extracted_content