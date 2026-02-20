from flask import Flask, render_template, request

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Contact form
@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    message = request.form.get("message")

    print("New message received")
    print("Name:", name)
    print("Message:", message)

    return "<h2>Thank you. Your message has been received.</h2>"


if __name__ == "__main__":
    app.run(debug=True)
