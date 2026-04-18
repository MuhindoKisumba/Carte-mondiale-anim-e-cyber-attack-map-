from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

def get_data():
    conn = psycopg2.connect(
        dbname="siem_ultra",
        user="postgres",
        password="password",
        host="localhost"
    )
    cur = conn.cursor()

    cur.execute("""
    SELECT source_ip, country
    FROM logs
    WHERE timestamp > NOW() - INTERVAL '1 minute'
    """)

    rows = cur.fetchall()
    cur.close()
    conn.close()

    return [{"ip": r[0], "country": r[1]} for r in rows]

@app.route("/attacks")
def attacks():
    return jsonify(get_data())

app.run(host="0.0.0.0", port=5000)
