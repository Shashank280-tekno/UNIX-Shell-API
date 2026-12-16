app.py
import sqlite3
import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="News Classification & Search API")
model = joblib.load("news_classifier.joblib")

def init_db():
    conn = sqlite3.connect("news.db")
    conn.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS articles 
        USING fts5(title, content, category);
    """)
    conn.commit()
    conn.close()

init_db()

class ArticleIn(BaseModel):
    title: str
    content: str

@app.post("/classify")
def classify_text(article: ArticleIn):
    text = f"{article.title} {article.content}"
    prediction = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]
    confidence = round(float(max(probabilities)), 4)
    return {"category": prediction, "confidence": confidence}

@app.post("/ingest")
def ingest_article(article: ArticleIn):
    text = f"{article.title} {article.content}"
    category = model.predict([text])[0]

    conn = sqlite3.connect("news.db")
    conn.execute(
        "INSERT INTO articles (title, content, category) VALUES (?, ?, ?)",
        (article.title, article.content, category)
    )
    conn.commit()
    conn.close()
    return {"status": "indexed", "assigned_category": category}

@app.get("/search")
def search_articles(q: str, category: str | None = None):
    if not q.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    conn = sqlite3.connect("news.db")
    if category:
        cursor = conn.execute(
            "SELECT title, content, category FROM articles WHERE articles MATCH ? AND category = ? ORDER BY rank",
            (q, category)
        )
    else:
        cursor = conn.execute(
            "SELECT title, content, category FROM articles WHERE articles MATCH ? ORDER BY rank",
            (q,)
        )
    results = [{"title": r[0], "content": r[1], "category": r[2]} for r in cursor.fetchall()]
    conn.close()
    return {"count": len(results), "results": results}
