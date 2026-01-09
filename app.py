from flask import Flask, render_template     
app = Flask(__name__)   # Flask constructor 
  
# A decorator used to tell the application 
# which URL is associated funciion 
@app.route('/mmnete')       
def hello(): 
    return render_template("index.html")

@app.route("/")
def start():
    return  render_template("index.html")




if __name__=='__main__': 
   app.run(debug=True)
