from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, World!"

@app.route("/about")
def about():
    return "this is about page"


@app.route("/home")
def home():
    return "this is home page"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)



