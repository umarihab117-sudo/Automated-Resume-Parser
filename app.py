from flask import Flask,render_template,request
import os
import resume_reader as rr
import extractor as e
import database as data
import web_search
app=Flask(__name__)
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
UPLOAD_FILE=os.path.join(BASE_DIR,"uploads")
app.config["UPLOAD_FILE"]=UPLOAD_FILE
os.makedirs(UPLOAD_FILE,exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload",methods=["POST"])
def uploading():
    if "resume" not in request.files:
        return "no file selected"
    file=request.files["resume"]
    if file.filename=="":
        return "no file selected"
    if not file.filename.lower().endswith((".pdf",".docx")):
        return "resume must be in PDF or DOCX"
    filepath=os.path.join(app.config["UPLOAD_FILE"],file.filename)
    file.save(filepath)
    text=rr.resume_read(filepath)
    d=e.extract(text)
    data.save(d)
    return render_template("result.html",data=d)
@app.route("/search",methods=["GET","POST"])
def search():
    if request.method=="POST":
        choice=request.form["choice"]
        value=request.form["value"]
        r=web_search.search(choice,value)
        return render_template("search_results.html",results=r)
    return render_template("Search.html")
if __name__=="__main__":
    app.run(debug=True)

