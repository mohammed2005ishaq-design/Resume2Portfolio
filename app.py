import PyPDF2
from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def extract_pdf_text(filepath):
    text = ""

    with open(filepath, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text


def generate_portfolio(resume_text):

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Mohammed Ishaq Portfolio</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                margin: 0;
                background: #f4f6f8;
            }}

            .hero {{
                background: #1f2937;
                color: white;
                text-align: center;
                padding: 60px;
            }}

            .hero h1 {{
                margin: 0;
                font-size: 48px;
            }}

            .hero p {{
                font-size: 20px;
            }}

            .section {{
                max-width: 1000px;
                margin: 30px auto;
                background: white;
                padding: 25px;
                border-radius: 10px;
            }}

            h2 {{
                color: #1f2937;
            }}

            pre {{
                white-space: pre-wrap;
                font-size: 15px;
            }}

        </style>

    </head>

    <body>

        <div class="hero">
            <h1>Mohammed Ishaq</h1>
            <p>AI Developer | Software Engineer | Problem Solver</p>
        </div>

        <div class="section">
            <h2>Resume Information</h2>
            <pre>{resume_text}</pre>
        </div>

    </body>
    </html>
    """

    with open("generated/index.html", "w", encoding="utf-8") as file:
        file.write(html)


@app.route("/")
def home():
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No file uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    resume_text = extract_pdf_text(filepath)

    generate_portfolio(resume_text)

    return """
    <h2>Portfolio Generated Successfully!</h2>

    <a href="/portfolio">
        View Portfolio
    </a>
    """


@app.route("/portfolio")
def portfolio():

    with open(
        "generated/index.html",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


if __name__ == "__main__":
    app.run(debug=True)