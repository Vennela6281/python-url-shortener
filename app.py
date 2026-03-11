from flask import Flask, request, redirect

app = Flask(__name__)

url_map = {}

@app.route('/', methods=['GET','POST'])
def home():
    if request.method == 'POST':
        long_url = request.form['url']
        short_code = str(len(url_map)+1)
        url_map[short_code] = long_url
        return "Short URL: /" + short_code

    return '''
    <h2>URL Shortener</h2>
    <form method="post">
    <input name="url" placeholder="Enter URL">
    <button type="submit">Shorten</button>
    </form>
    '''

@app.route('/<short>')
def redirect_url(short):
    return redirect(url_map[short])
