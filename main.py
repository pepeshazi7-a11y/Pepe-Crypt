from flask import Flask 
import threading 
import os 

app=Flask("name")

@app.route("/")
def home():
  return "Pepe Crtpt is alive"

  port=int(os.environ.get("PORT",10000))
  app.run(host="0.0.0.0",port=port)
