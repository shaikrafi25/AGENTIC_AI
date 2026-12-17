
from flask import Flask, render_template
from db import query

app = Flask(__name__)


@app.route("/")
def feedback_dashboard():
    sql = """
        SELECT
            f.feedback_id,
            c.name AS customer_name,
            c.email,
            f.order_id,
            f.rating,
            f.feedback,
            f.created_at,
            CASE
                WHEN f.rating > 3 THEN 'Good'
                WHEN f.rating < 3 THEN 'Bad'
                ELSE 'Neutral'
            END AS category
        FROM feedback f
        JOIN orders o ON o.order_id = f.order_id
        JOIN customers c ON c.customer_id = o.customer_id
        ORDER BY f.feedback_id
    """

    rows = [dict(row) for row in query(sql)]

    summary = {
        "total": len(rows),
        "good": sum(1 for row in rows if row["category"] == "Good"),
        "bad": sum(1 for row in rows if row["category"] == "Bad"),
        "neutral": sum(1 for row in rows if row["category"] == "Neutral"),
    }

    return render_template(
        "feedback.html",
        feedback=rows,
        summary=summary
    )


if __name__ == "__main__":
    app.run(debug=True)
