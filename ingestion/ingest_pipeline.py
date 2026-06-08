from ingestion.s3_loader import list_files, download_file
from ingestion.pdf_parser import extract_text
from ingestion.chunking import create_chunks
from ingestion.pinecone_upsert import upsert_chunks


def ingest_documents():

    print("STEP 1 : Started ingestion")

    files = list_files()

    print(f"STEP 2 : Found Files -> {files}")

    for file_name in files:

        print(f"\nSTEP 3 : Processing -> {file_name}")

        pdf_path = download_file(file_name)

        print(f"STEP 4 : Downloaded -> {pdf_path}")

        text = extract_text(pdf_path)

        print(
            f"STEP 5 : Extracted Text Length -> {len(text)}"
        )

        chunks = create_chunks(text)

        print(
            f"STEP 6 : Total Chunks -> {len(chunks)}"
        )

        upsert_chunks(
            chunks=chunks,
            source=file_name
        )

        print(
            f"STEP 7 : Uploaded Chunks -> {file_name}"
        )

    print("STEP 8 : ALL FILES COMPLETED")