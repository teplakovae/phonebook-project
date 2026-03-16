from flask import Flask, render_template, request, redirect, url_for, flash
import database as db

app = Flask(__name__)
app.secret_key = 'your-secret-key-12345'

@app.route('/')
def index():
    """Home page - contacts list"""
    contacts = db.get_all_contacts()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    """Add contact page"""
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        patronymic = request.form.get('patronymic', '')
        phone = request.form['phone']
        note = request.form.get('note', '')
        
        try:
            contact_id = db.add_contact(first_name, last_name, phone, patronymic, note)
            flash('Contact added successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error: {str(e)}', 'error')
    
    return render_template('add_edit.html', contact=None)

@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
def edit_contact(contact_id):
    """Edit contact page"""
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        patronymic = request.form.get('patronymic', '')
        phone = request.form['phone']
        note = request.form.get('note', '')
        
        try:
            db.update_contact(contact_id, first_name, last_name, phone, patronymic, note)
            flash('Contact updated!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error: {str(e)}', 'error')
    
    contact = db.get_contact(contact_id)
    if not contact:
        flash('Contact not found', 'error')
        return redirect(url_for('index'))
    
    return render_template('add_edit.html', contact=contact)

@app.route('/delete/<int:contact_id>')
def delete_contact(contact_id):
    """Delete contact"""
    try:
        db.delete_contact(contact_id)
        flash('Contact deleted', 'success')
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/search')
def search():
    """Search contacts"""
    query = request.args.get('q', '')
    if query:
        contacts = db.search_contacts(query)
    else:
        contacts = db.get_all_contacts()
    
    return render_template('index.html', contacts=contacts, search_query=query)

if __name__ == '__main__':
    db.init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
