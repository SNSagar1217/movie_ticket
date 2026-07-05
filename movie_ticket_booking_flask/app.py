
from flask import Flask,render_template,request,redirect
import sqlite3
app=Flask(__name__)
DB='bookings.db'
def init():
 c=sqlite3.connect(DB);c.execute("""create table if not exists bookings(
 id integer primary key autoincrement, customer text,movie text,seat text,tickets int,comments text)""");c.commit();c.close()
init()
@app.route("/",methods=["GET","POST"])
def home():
 if request.method=="POST":
  if request.form["action"]=="Book Ticket":
   con=sqlite3.connect(DB)
   con.execute("insert into bookings(customer,movie,seat,tickets,comments) values(?,?,?,?,?)",
   (request.form["customer"],request.form["movie"],request.form["seat"],request.form["tickets"],request.form["comments"]))
   con.commit();con.close()
   return redirect("/")
 return render_template("index.html")
@app.route("/view")
def view():
 con=sqlite3.connect(DB);rows=con.execute("select * from bookings").fetchall();con.close()
 return render_template("view.html",rows=rows)
@app.route("/cancel/<int:id>")
def cancel(id):
 con=sqlite3.connect(DB);con.execute("delete from bookings where id=?",(id,));con.commit();con.close()
 return redirect("/view")
if __name__=="__main__": app.run()
