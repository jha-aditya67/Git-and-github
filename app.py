from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

MONGO_URI = "mongodb+srv://adityajha6758_db_user:7RluicnbfrQ577yo@cluster0.odi93hy.mongodb.net/?appName=Cluster0"

client = MongoClient(MONGO_URI)

db = client["collegeDB"]
collection = db["students"]
todo_collection = db["todoitems"]

@app.route('/todo')
def todo():
    return render_template('todo.html')

@app.route('/')
def home():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = {
            "name": request.form['name'],
            "email": request.form['email']
        }

        collection.insert_one(data)

        return redirect(url_for('success'))
    except Exception as e:
        return render_template('form.html', error=str(e))

@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    try:
        item = {
            "itemName": request.form['itemName'],
            "itemDescription": request.form['itemDescription']
        }

        todo_collection.insert_one(item)

        return "To-Do Item Stored Successfully"

    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True)
