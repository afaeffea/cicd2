from flask import Flask
import os
import requests
from requests.auth import HTTPBasicAuth
app = Flask(__name__)
app.config['TESTING'] = True

@app.route('/')
def hello():
    print("Hello, CI/CD World!")
    return "Hello, CI/CD World!"

JENKINS_URL = "http://localhost:8080"
JOB_NAME = "cicd"
USER = "admin"
TOKEN = "110e19e7a3a2c1a1bf376d36c85e63117a"

url = f"{JENKINS_URL}/job/{JOB_NAME}/build"
response = requests.post(url, auth=HTTPBasicAuth(USER, TOKEN))

print(response.status_code)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

    