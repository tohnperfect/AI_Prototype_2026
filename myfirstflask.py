from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys 

app = Flask(__name__)

@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Thanapong"

if __name__ == "__main__":   # run code 
    app.run(host='0.0.0.0',debug=True,port=5001)#host='localhost' = run on internet ,port=5001