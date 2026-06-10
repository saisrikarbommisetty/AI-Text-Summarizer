from flask import Flask, render_template, request
from model.summarizer import summarize_text
import time

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/summarize", methods=["POST"])
def summarize():

    text = request.form.get("text", "")

    start_time = time.time()

    result = summarize_text(text)

    end_time = time.time()

    processing_time = round(
        end_time - start_time,
        2
    )

    return render_template(
        "index.html",
        original_text=text,
        summary=result["summary"],
        similarity=result["similarity"],
        quality_score=result["quality_score"],
        original_words=result["original_words"],
        summary_words=result["summary_words"],
        compression_ratio=result["compression_ratio"],
        processing_time=processing_time
    )


if __name__ == "__main__":
    app.run(debug=True)