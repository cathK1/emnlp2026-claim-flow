
import json
import duckdb
from pathlib import Path
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

pdf_path = Path("../papers/W17-5107.pdf")
options = PdfPipelineOptions(do_ocr=False)
converter = DocumentConverter(
    format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options)}
)

document = converter.convert(pdf_path).document
full_view = document.export_to_dict()
tables = []
for table in document.tables:
    tables.append(table.export_to_markdown(doc=document))
processed = {
    "document" : full_view,
    "tables_markdown" : tables,
    }

with duckdb.connect("db/full_check.duckdb") as db:
    db.execute(Path("schema.sql").read_text())
    db.execute(
        """INSERT OR REPLACE INTO doc_views
        (en_paper_id, view_full_json, tables_markdown_json, text_status)
        VALUES (?, ?, ?, ?)""",
        [pdf_path.stem, json.dumps(full_view), json.dumps(tables), "full_pdf_test"],
        )
print("Pages:", len(document.pages))
print("Tables:", len(tables))

with duckdb.connect("db/aclanthology.duckdb") as db:
    db.execute(Path("schema.sql").read_text())
    db.execute(
        """INSERT INTO processed (full_id, processed)
        VALUES (?, ?)
        ON CONFLICT (full_id) DO UPDATE SET processed = EXCLUDED.processed""",
        [pdf_path.stem, json.dumps(processed)],
    )
print("Saved paper:", pdf_path.stem)