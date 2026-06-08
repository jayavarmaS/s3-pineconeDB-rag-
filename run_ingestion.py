print("===== RUN_INGESTION STARTED =====")

from ingestion.ingest_pipeline import ingest_documents

print("===== IMPORT SUCCESS =====")

if __name__ == "__main__":
    print("===== CALLING INGEST_DOCUMENTS =====")
    ingest_documents()
    print("===== INGESTION FINISHED =====")