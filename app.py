import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify

load_dotenv()

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

def get_random_quote(category_id=None):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            if category_id:
                cur.execute("""
                    SELECT q.id, q.text, q.author,
                    c.name AS category
                    FROM quotes q
                    JOIN categories c ON c.id = q.category_id
                    WHERE q.category_id = %s
                    ORDER BY RANDOM()
                    LIMIT 1""", (category_id,))
            else:
                cur.execute("""
                    SELECT q.id, q.text, q.author,
                            c.name AS category
                    FROM quotes q
                    JOIN categories c ON c.id = q.category_id
                    ORDER BY RANDOM()
                    LIMIT 1""")
            return cur.fetchone()
    finally:
        conn.close()

def get_categories():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name FROM categories ORDER BY id")
            return cur.fetchall()
    finally:
        conn.close()

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/api/quote/random")
def random_quote():
    category_id = request.args.get('category', type=int)
    quote = get_random_quote(category_id)
    if not quote:
        return jsonify({"error": 'Brak cytatów'}), 404
    return jsonify(dict(quote))

@app.route('/api/categories')
def categories():
    cats = get_categories()
    return jsonify([dict(c) for c in cats])

if __name__ == "__main__":
    app.run(debug=True)