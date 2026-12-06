from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['GET', 'POST'])
def check_marks():
    if request.method == 'POST':
        marks = int(request.form['marks'])
        if marks >= 50:
            result = f"Congratulations! You passed with {marks} marks."
        else:
            result = f"You scored {marks} marks. Keep practicing and try again!"
        return render_template('index.html', output=result)
    
    
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
