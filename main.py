from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def main_page():
    name = request.form.get('name')
    return render_template('sample.html', name=name)

app.run(debug=True)
