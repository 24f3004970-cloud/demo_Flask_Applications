from flask import Flask,request,make_response
app=Flask('__name__')

@app.route('/')
def index():
    return "<h1>Hello, World</h1>",201
@app.route('/world')
def world():
    response=make_response('Hello,World\n')
    response.status_code=202
    response.headers['content-type']='application/octate-stream'
    return response

@app.route('/hello',methods=['POST','GET'])
def hello():
    if request.method=='GET':
        return 'You have made a GET request'
    elif request.method=='POST':
        return 'you have made a post request'
    else:
        return 'you will not see this message'
    #return "hello there, again!"

@app.route('/greet/<name>')
def greet(name):
    return f'Hello,{name}'
@app.route('/add/<int:number1>/<int:number2>')
def add(number1,number2):
    return f'{number1}+{number2}={number1+number2}'

@app.route('/handle_url_params')
def handle_params():
    if 'greetings' in request.args.keys() and 'name' in request.args.keys():
        greeting=request.args['greetings']
        name=request.args.get('name') #get method also returns the value stored in key variable 'name'
        return f'{greeting},{name}'
    else:
        return 'Some parameters missing'


if __name__=='__main__':
    app.run(host='0.0.0.0',port=5555,debug=True)
