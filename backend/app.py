import os
from flask import Flask, render_template, request, redirect, url_for, flash

base_dir = os.path.dirname(os.path.abspath(__file__)) 
template_dir = os.path.join(base_dir, '../frontend/templates')
static_dir = os.path.join(base_dir, '../frontend/static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

app.secret_key = 'clave_super_secreta_barberia_render' 

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/servicios')
def servicios():
    return render_template('servicios.html')

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

if __name__ == '__main__':
    app.run(debug=True)