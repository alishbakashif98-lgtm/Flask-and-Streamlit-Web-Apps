## How can we integrate html page with our application


from flask import Flask,render_template

## render_template will be responsible in redirecting to that particular html page

'''
It creates an instance of the Flask class,
which will be your WSGI (Web Server Gateway Interface) application.
'''

#### WSGI Application

app=Flask(__name__)

@app.route("/")
def Welcome():
    return "<html><H1>Welcome to the flask course</H1></html>"

@app.route("/index")
def index():
    return render_template('index.html')


@app.route("/about")
def about():
    return render_template('about.html')


if __name__=="__main__":
    app.run(debug=True)