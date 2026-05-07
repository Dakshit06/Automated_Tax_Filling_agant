from sqlalchemy import text
from app.database import SessionLocal

class TaxRetriever:
    def __init__(self):
        self._ensure_storage()

    def _ensure_storage(self) -> None:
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
            db.execute(text("""
                CREATE INDEX IF NOT EXISTS idx_tax_rules_documents_search
                ON tax_data.tax_rules_documents
                USING GIN (to_tsvector('english', content))
            """))
            db.commit()
        finally:
            db.close()

    def retrieve(self, query: str, n_results: int = 3) -> list[str]:
        if not query.strip():
            return []

        db = SessionLocal()
        try:
            result = db.execute(
                text("""
                    SELECT content
                    FROM tax_data.tax_rules_documents
                    WHERE to_tsvector('english', content) @@ plainto_tsquery('english', :query)
                    ORDER BY ts_rank(to_tsvector('english', content), plainto_tsquery('english', :query)) DESC
                    LIMIT :n_results
                """),
                {"query": query, "n_results": n_results},
            )
            documents = [row[0] for row in result.fetchall()]

            if documents:
                return documents

            fallback_result = db.execute(
                text("""
                    SELECT content
                    FROM tax_data.tax_rules_documents
                    WHERE content ILIKE :query_pattern
                    LIMIT :n_results
                """),
                {"query_pattern": f"%{query}%", "n_results": n_results},
            )
            return [row[0] for row in fallback_result.fetchall()]
        except Exception as e:
            print(f"Error retrieving documents: {e}")
            return []
        finally:
            db.close()

if __name__ == "__main__":
    retriever = TaxRetriever()
    results = retriever.retrieve("What is the tax slab for 10 lakhs?")
    print("Results:", results)
