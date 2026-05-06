from flask import Flask, render_template, url_for,redirect,request

app=Flask(__name__)

@app.route('/')
def welcome():
   return render_template('index.html')

@app.route('/submit',methods=['GET','POST'])
def submit():
   total_score=0
   if request.method=='POST':
      science=float(request.form['science'])
      math=float(request.form['maths'])
      c=float(request.form['c'])
      data_science=float(request.form['data science'])
   
   total_score=(math+science+c+data_science)/4
   return redirect(url_for('result',score=total_score))

@app.route('/result/<int:score>')
def result(score):
   res=''
   if score>=50:
      res='PASSSS'
   else:
      res='FAILLLLLL'
   return render_template('result.html',result=res,score=score)
   
if __name__=="__main__":
   app.run(debug=True)