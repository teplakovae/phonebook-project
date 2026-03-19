from flask import Flask, render_template, request, redirect, url_for
import database as db

app = Flask(__name__)

@app.route('/')
def index():
    contacts = db.get_all_contacts()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        phone = request.form['phone']
        db.add_contact(first_name, last_name, phone)
        return redirect(url_for('index'))
    return render_template('form.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        phone = request.form['phone']
        db.update_contact(id, first_name, last_name, phone)
        return redirect(url_for('index'))
    contact = db.get_contact(id)
    return render_template('form.html', contact=contact)

@app.route('/delete/<int:id>')
def delete(id):
    db.delete_contact(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
