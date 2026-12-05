from flask import Flask,render_template,request

app=Flask(__name__)


@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/content')
def content():
    return render_template('content.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')
@app.route('/upload',methods=['POST'])
def upload():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
    if username=='admin' and password=='admin':
        return render_template('upload.html')
    else:
        return "invalid login"
    
if __name__==('__main__'):
        app.run(debug=True)
