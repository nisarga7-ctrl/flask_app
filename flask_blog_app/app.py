from flask import Flask,request,jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS

app=Flask(__name__)

CORS(app)

app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']='roottoor'
app.config['MYSQL_DB']='aug_cse' 
mysql=MySQL(app)

@app.route('/')
def index():
    return("hello world")

@app.route('/save_blog',methods=["POST"])
def register_save():
    json=request.get_json()
    #title=request.form['title']
    #Content=request.form['content']
    title=json.get("title")
    content=json.get("content")
    cur=mysql.connection.cursor()
    sql="INSERT INTO blog(title,content)values(%s,%s)"
    val=[title,content]
    cur.execute(sql,val)
    mysql.connection.commit()
    cur.close()
    return"success"

@app.route('/update_blog',methods=['POST'])
def register_update():
    json=request.get_json()
    #title=request.form['title']
    #Content=request.form['content']
    title=json.get("title")
    id=json.get("id")
    content=json.get("content")
    cur=mysql.connection.cursor()
    sql="UPDATE blog SET title=%s,content=%s where id=%s"
    val=[title,content,id]
    cur.execute(sql,val)
    mysql.connection.commit()
    cur.close()
    return"success"

@app.route('/delete_blog',methods=['POST'])
def register_delete():
    json=request.get_json()
    id=json.get("id")
    cur=mysql.connection.cursor()
    sql="DELETE FROM blog  where id=%s"
    val=[id]
    cur.execute(sql,val)
    mysql.connection.commit()
    cur.close()
    return"success"

@app.route('/select_blog',methods=['GET'])
def register_select():
    cur=mysql.connection.cursor()
    sql="SELECT * FROM blog"
    cur.execute(sql)
    results = cur.fetchall()
    cur.close()
    return jsonify(results)


if __name__=='main':
    app.run()
