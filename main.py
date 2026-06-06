from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index_page():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def main_page():
    name = request.form.get('name')

    imgs = ['image.png', 'image2.png', 'image copy.png']

    return render_template('samplevars.html', name=name, image=random.choice(imgs))

app.run(debug=True)
