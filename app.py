import os
from flask import Flask
app = Flask(__name__)
@app.route('/')
def index():
    return "Star Apple E-commerce"
if __name__ == '__main__':
    app.run(debug=True)
