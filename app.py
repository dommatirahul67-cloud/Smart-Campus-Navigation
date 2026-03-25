from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Smart Campus Navigation System</h1>
    <p>Select Location:</p>
    <ul>
        <li><a href='/library'>Library</a></li>
        <li><a href='/canteen'>Canteen</a></li>
        <li><a href='/office'>Office</a></li>
        <li><a href='/lab'>Computer Lab</a></li>
    </ul>
    """

@app.route('/library')
def library():
    return "<h2>Library</h2><p>Block A, 1st Floor<br>Timings: 9AM - 5PM</p>"

@app.route('/canteen')
def canteen():
    return "<h2>Canteen</h2><p>Ground Floor<br>Timings: 8AM - 6PM</p>"

@app.route('/office')
def office():
    return "<h2>Admin Office</h2><p>Admin Block<br>Timings: 9AM - 4PM</p>"

@app.route('/lab')
def lab():
    return "<h2>Computer Lab</h2><p>Block B, 2nd Floor</p>"

if __name__ == '__main__':
    app.run(debug=True)