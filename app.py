from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db_connection

app = Flask(__name__)
app.secret_key = 'secret-key'
init_db()

@app.route('/')
def index():
    conn = get_db_connection()
    contacts = conn.execute('SELECT * FROM contacts ORDER BY name').fetchall()
    conn.close()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        name = request.form['name'].strip()
        phone = request.form['phone'].strip()
        email = request.form['email'].strip()
        address = request.form['address'].strip()
        notes = request.form['notes'].strip()

        if not name:
            flash('Name is required!')
        else:
            conn = get_db_connection()
            conn.execute('INSERT INTO contacts (name, phone, email, address, notes) VALUES (?, ?, ?, ?, ?)',
                         (name, phone, email, address, notes))
            conn.commit()
            conn.close()
            flash('Contact added successfully!')
            return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit(id):
    conn = get_db_connection()
    contact = conn.execute('SELECT * FROM contacts WHERE id = ?', (id,)).fetchone()

    if contact is None:
        conn.close()
        flash('Contact not found!')
        return redirect(url_for('index'))

    if request.method == 'POST':
        name = request.form['name'].strip()
        phone = request.form['phone'].strip()
        email = request.form['email'].strip()
        address = request.form['address'].strip()
        notes = request.form['notes'].strip()

        if not name:
            flash('Name is required!')
        else:
            conn.execute('''UPDATE contacts 
                            SET name = ?, phone = ?, email = ?, address = ?, notes = ?
                            WHERE id = ?''',
                         (name, phone, email, address, notes, id))
            conn.commit()
            conn.close()
            flash('Contact updated successfully!')
            return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', contact=contact)

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM contacts WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Contact deleted!')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)