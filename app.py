from collections import Counter
from flask import Flask, request, render_template

app = Flask(__name__)

def clean_counter(counter):
    cleaned_counter = {}
    for key, value in counter.items():
        cleaned_key = key.strip().lower()
        if cleaned_key in cleaned_counter:
            cleaned_counter[cleaned_key] += value
        else:
            cleaned_counter[cleaned_key] = value
    return cleaned_counter

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == "POST":
        inserted_text = request.form.get('text')
        words = inserted_text.split()
        word_count = Counter(words)
        word_count = clean_counter(word_count)
        return render_template('index.html', word_count=word_count)
    return render_template('index.html')


if __name__ == "__main__":
    app.run(debug=True)
