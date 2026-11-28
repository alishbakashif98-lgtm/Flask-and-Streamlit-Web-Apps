## Building URL dynamically
## Variable rule
## Jinja 2 template engine

## jinja 2 template engine
'''
There are multiple ways specifically to read the data source from
the backened in the html page

1) {{ }} expressions to print output in HTML
2) {%...%} conditions,for loops etc
3) {#...#} This is for single line comments
'''

from flask import Flask,render_template,request,redirect,url_for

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

@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')


@app.route("/about")
def about():
    return render_template('about.html')



@app.route('/submit1',methods=['GET','POST'])
def submit1():
    if request.method=='POST':
        name=request.form['name']
        return f"Hello {name}!"
    return render_template('form.html')


## Variable rule

@app.route('/success/<int:score>') ## <score> is a parameter
def success(score):
    res=""
    if score>=50:
        res="Passed"
    else:
        res="Failed"

    return render_template('result.html',results=res)  ## if we want to read res in html page so we will give paeameter
    ## res have some kind of data source and we need to take this particular data and read it in result.html


## Variable Rule
@app.route('/successres/<int:score>') ## <score> is a parameter
def successres(score):
    res=""
    if score>=50:
        res="Passed"
    else:
        res="Failed"

    exp={'score':score,'res':res}

    return render_template('result1.html',results=exp) 


## Variable Rule
@app.route('/successif/<int:score>') ## <score> is a parameter
def successif(score):

    return render_template('result2.html',results=score)


@app.route("/fail/int:<score>")
def fail(score):
    return render_template('result2.html',results=score)

@app.route("/submit",methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science'])
        maths=float(request.form['maths'])
        C=float(request.form['C'])
        datascience=float(request.form['datascience'])
    else:
        return render_template('getresult.html')
    total_score=(science+maths+C+datascience)/4

    return redirect(url_for('successres',score=total_score))


if __name__=="__main__":
    app.run(debug=True)