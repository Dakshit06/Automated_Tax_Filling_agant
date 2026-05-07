import os
from sqlalchemy import text
from app.database import SessionLocal

# Settings
DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "tax_rules.txt")

def ingest_data():
    print(f"Ingesting data from {DATA_FILE} into PostgreSQL")
    
    # Read Data
    if not os.path.exists(DATA_FILE):
        print(f"File {DATA_FILE} not found.")
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        file_content = f.read()
    
    # Simple splitting by paragraphs
    documents = [chunk.strip() for chunk in file_content.split("\n\n") if chunk.strip()]
    metadatas = [{"source": "tax_rules.txt"} for _ in documents]
    
    if not documents:
        print("No documents found to ingest.")
        return

    db = SessionLocal()
    try:
        db.execute(text("CREATE SCHEMA IF NOT EXISTS tax_data"))
        db.execute(text("""
            CREATE TABLE IF NOT EXISTS tax_data.tax_rules_documents (
                id SERIAL PRIMARY KEY,
                content TEXT NOT NULL,
                source TEXT NOT NULL DEFAULT 'tax_rules.txt',
                created_at TIMESTAMP DEFAULT NOW()
            )
        """))
        db.execute(text("TRUNCATE TABLE tax_data.tax_rules_documents"))

        for i, doc in enumerate(documents):
            db.execute(
                text("""
                    INSERT INTO tax_data.tax_rules_documents (content, source)
                    VALUES (:content, :source)
                """),
                {"content": doc, "source": metadatas[i]["source"]},
            )

        db.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_tax_rules_documents_search
            ON tax_data.tax_rules_documents
            USING GIN (to_tsvector('english', content))
        """))
        db.commit()
    finally:
        db.close()

    print(f"Successfully ingested {len(documents)} documents into tax_data.tax_rules_documents")

if __name__ == "__main__":
    ingest_data()
