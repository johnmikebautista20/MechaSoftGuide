from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/software1')
def software1():
    return render_template('software1.html')

@app.route('/software2')
def software2():
    return render_template('software2.html')

@app.route('/software3')
def software3():
    return render_template('software3.html')

@app.route('/software4')
def software4():
    return render_template('software4.html')

if __name__ == '__main__':
    app.run(debug=True)
