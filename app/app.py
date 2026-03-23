from flask import Flask, render_template, request, redirect, url_for
import database as db

app = Flask(__name__)

@app.route('/')
def index():
    contacts = db.get_all()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        db.add(
            request.form['first_name'],
            request.form['last_name'],
            request.form['phone'],
            request.form.get('patronymic', ''),
            request.form.get('note', '')
        )
        return redirect(url_for('index'))
    return render_template('form.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    if request.method == 'POST':
        db.update(
            id,
            request.form['first_name'],
            request.form['last_name'],
            request.form['phone'],
            request.form.get('patronymic', ''),
            request.form.get('note', '')
        )
        return redirect(url_for('index'))
    contact = db.get_one(id)
    return render_template('form.html', contact=contact)

@app.route('/delete/<int:id>')
def delete(id):
    db.delete(id)
    return redirect(url_for('index'))

@app.route('/search')
def search():
    q = request.args.get('q', '')
    if q:
        contacts = db.search(q)
    else:
        contacts = db.get_all()
    return render_template('index.html', contacts=contacts, q=q)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
