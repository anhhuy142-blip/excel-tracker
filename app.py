from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file.filename == '':
        return 'Không có file được chọn'
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    df = pd.read_excel(filepath)
    table_html = df.to_html(classes='table table-striped table-bordered', index=False)
    return render_template('index.html', table=table_html, filename=file.filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
