###Integrae HTML W flask
##Http verb GET AND POST

#JIJA2TEMPLATE
'''
{%...%} for  if else,for loops
{{   }} expressions to print o/p
{#...#} for comments
'''
from flask import Flask,redirect,url_for,render_template,request

##wsgi application
app=Flask(__name__)

@app.route('/')
def welcome():
   return render_template('index.html')

#build url dynamically
@app.route('/success/<int:score>')
def success(score):
   res=''
   if score>=50:
      res='pass'
   else:
      res='fail'
   exp={'score':score,'res':res}
   return render_template('result.html',result=exp)

@app.route('/fail/<int:score>')
def fail(score):
   return "the person has failed with "+str(score)

##result checker
@app.route('/result/<int:score>')
def result(score):
   result=""
   if score<50:
      result='fail'
   else:
      result="success"
   return redirect(url_for(result,score=score))

#result checker html page
@app.route('/submit',methods=['POST','GET'])
def submit():
   
   total_score=0
   
   if request.method=='POST':
      science=float(request.form["science"])
      maths=float(request.form["maths"])
      c=float(request.form["c"])
      data_science=float(request.form["data science"])
      total_score=(science+maths+c+data_science)/4
      
   return redirect(url_for('success',score=total_score))

   
if __name__=="__main__":
   app.run(debug=True)