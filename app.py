from flask import Flask, render_template, request
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/scrape', methods=['POST'])
def scrape():
    query = request.form['query']
    url = f"https://www.google.com/search?tbm=isch&q={query}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")
    images = []
    for img_tag in soup.find_all("img"):
        img_url = img_tag.get("src")
        if img_url and "http" in img_url:
            images.append(img_url)

    return render_template("result.html", query=query, images=images)

if __name__ == "__main__":
    app.run(debug=True)
