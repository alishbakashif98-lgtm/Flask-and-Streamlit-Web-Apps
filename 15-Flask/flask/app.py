from flask import Flask  # Imports the Flask class from the flask module

'''
It creates an instance of the Flask class,
which will be your WSGI (Web Server Gateway Interface) application.
'''

#### WSGI Application

app = Flask(__name__)  
# decorator if i write slash after url then this welcome function will execute
@app.route("/")    ## "/" basically means this is my home page
def Welcome():
    return "Welcome to this flask course.This should be an amazing course"


## 2nd route
@app.route("/index")    
def index():
    return "Welcome to the index page"





'''
This is the entry point of any Python script.
Python sets __name__ to "__main__" when the file is executed directly.
'''

# 2. This check ensures the development server only starts when you run python app.py directly, not when imported as a module.
if __name__ == "__main__":
    ## to implement changes we have to restart the flask server, press Ctrl + C in the terminal to stop it, then run python app.py again 
    ##(or set debug=True to restart automatically on save).
    app.run(debug=True)  