from flask import Flask,redirect,url_for

##wsgi application
app=Flask(__name__)

@app.route('/')
def welcome():
   return "welcome to my youtube channel haha"

@app.route('/members')
def wecls():
   return "baba boom bush"

#build url dynamically
@app.route('/success/<int:score>')
def success(score):
   return "the person has passed with "+str(score)

@app.route('/fail/<int:score>')
def fail(score):
   return "the person has passed with "+str(score)

##result checker
@app.route('/result/<int:score>')
def result(score):
   result=""
   if score<50:
      result='fail'
   else:
      result="success"
   return redirect(url_for(result,score=score))
      

   
if __name__=="__main__":
   app.run(debug=True)