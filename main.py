from flask import Flask, render_template

sayt = Flask(__name__)

@sayt.route("/")
def index():
        return render_template("index.html")


if __name__ == "__main__":
        sayt.run(debug=True)