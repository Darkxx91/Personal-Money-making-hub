from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/methods')
def methods():
    dummy_methods = [
        "Method 1: AI-Powered Content Creation",
        "Method 2: Niche Dropshipping Automation",
        "Method 3: Affiliate Marketing with Programmatic SEO"
    ]
    return render_template('methods.html', methods=dummy_methods)

if __name__ == '__main__':
    app.run(debug=True)
