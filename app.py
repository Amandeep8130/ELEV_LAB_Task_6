from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.secret_key = "your-secret-key"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        if not name or not email or not message:
            flash("Please fill out all fields.", "error")
        else:
            print(f"Message from {name} ({email}): {message}")
            flash("Thanks for your message!", "success")
        return redirect("/contact")
    return render_template("contact.html")

# ✅ This must be outside all route functions
if __name__ == "__main__":
    app.run(debug=True)
