from flask import Flask, render_template, url_for, request
app = Flask(__name__)
@app.route("/")
def home():
    return render_template('index.html')
if __name__ == "__main__":
    app.run(debug=True)

@app.route("/send", method=['POST'])
def send():
    if request.method == 'POST' :
        num1 =  request.form['num']