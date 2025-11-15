from flask import Flask, render_template, request
import json, os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/log', methods=['POST'])
def log_event():
    os.makedirs('logs', exist_ok=True)
    with open('logs/interactions.log', 'a', encoding='utf-8') as f:
        f.write(request.data.decode() + '\n')
    return ('', 204)

if __name__ == '__main__':
    print("✅ Flask running at http://127.0.0.1:5000")
    app.run(debug=True)
