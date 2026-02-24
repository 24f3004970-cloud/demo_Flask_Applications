from flask import Flask,request,make_response
app=Flask('__name__')

@app.route('/world')
def world():
    response=make_response('Hello,World\n')
    response.status_code=202
    response.headers['content-type']='application/octate-stream'
    return response

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5555,debug=True)
