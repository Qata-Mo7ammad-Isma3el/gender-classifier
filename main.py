from flask import Flask
from app import views
import sys
import os

# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

app = Flask(__name__) # webserver gateway interface (WSGI)

app.add_url_rule(rule='/' , endpoint='Home' , view_func=views.index)
app.add_url_rule(rule='/app/' , endpoint='App' , view_func=views.app)
app.add_url_rule(
    rule='/app/gender' , 
    endpoint='Gender' ,
    view_func=views.gender_app,
    methods=['GET' , 'POST'])

if __name__ == '__main__':
    app.run(debug=True)