# test_simple.py
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World!"

print("BEFORE app.run - this should print!")
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
print("AFTER app.run - this won't print until server stops")