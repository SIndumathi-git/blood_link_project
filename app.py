from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# ---------- DATABASE CONNECTION ----------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="vignesh@24!",
        database="blood_link"
    )

# ---------- HOME ROUTE ----------
@app.route('/')
def home():
    return render_template('home.html')


# ---------- VIEW DONORS ----------
@app.route('/donors')
def donors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM donors")
    donors = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('donors.html', donors=donors)


# ---------- ADD DONOR ----------
@app.route('/add_donor', methods=['GET', 'POST'])
def add_donor():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        blood_group = request.form['blood_group']
        city_id = request.form['city_id']
        contact = request.form['contact']
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO donors (Name, Age, Blood_group, City_id, Contact, Donation_count)
            VALUES (%s, %s, %s, %s, %s, 0)
        """, (name, age, blood_group, city_id, contact))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/donors')

    return render_template('add_donor.html')


# ---------- DELETE DONOR ----------
@app.route('/delete_donor/<int:donor_id>')
def delete_donor(donor_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Delete matches related to this donor first
    cursor.execute("DELETE FROM matches WHERE Donor_id = %s", (donor_id,))
    
    # Now delete donor
    cursor.execute("DELETE FROM donors WHERE Donor_id = %s", (donor_id,))
    
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/donors')




# ---------- VIEW RECIPIENTS ----------
@app.route('/recipients')
def recipients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM recipients")
    recipients = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('recipients.html', recipients=recipients)


# ---------- ADD RECIPIENT ----------
@app.route('/add_recipient', methods=['GET', 'POST'])
def add_recipient():
    if request.method == 'POST':
        name = request.form['name']
        blood_group = request.form['blood_group']
        city_id = request.form['city_id']
        contact = request.form['contact']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO recipients (Recipient_name, Blood_group, City_id, Contact, Request_time, Status)
            VALUES (%s, %s, %s, %s, NOW(), 'Pending')
        """, (name, blood_group, city_id, contact))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/recipients')

    return render_template('add_recipient.html')


# ---------- DELETE RECIPIENT ----------
@app.route('/delete_recipient/<int:recipient_id>')
def delete_recipient(recipient_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Delete matches related to this recipient first
    cursor.execute("DELETE FROM matches WHERE Request_id = %s", (recipient_id,))
    
    # Now delete recipient
    cursor.execute("DELETE FROM recipients WHERE Request_id = %s", (recipient_id,))
    
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/recipients')


# ---------- VIEW MATCHES ----------
@app.route('/matches')
def matches():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT m.Match_id, d.Name AS Donor, r.Recipient_name AS Recipient, d.Blood_group
        FROM matches m
        JOIN donors d ON m.Donor_id = d.Donor_id
        JOIN recipients r ON m.Request_id = r.Request_id
    """)
    matches = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('matches.html', matches=matches)


# ---------- ADD MATCH ----------
@app.route('/add_match', methods=['GET', 'POST'])
def add_match():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT Donor_id, Name FROM donors")
    donors = cursor.fetchall()
    cursor.execute("SELECT Request_id, Recipient_name FROM recipients")
    recipients = cursor.fetchall()

    if request.method == 'POST':
        donor_id = request.form['donor_id']
        request_id = request.form['request_id']

        # Insert match
        cursor.execute("INSERT INTO matches (Donor_id, Request_id, Match_time, Thank_you_shown) VALUES (%s, %s, NOW(), 0)", (donor_id, request_id))

        # Update donor donation count
        cursor.execute("UPDATE donors SET Donation_count = Donation_count + 1 WHERE Donor_id = %s", (donor_id,))

        conn.commit()
        cursor.close()
        conn.close()
        return render_template('add_match.html', donors=donors, recipients=recipients, success=True)

    cursor.close()
    conn.close()
    return render_template('add_match.html', donors=donors, recipients=recipients)


# ---------- DELETE MATCH ----------
@app.route('/delete_match/<int:match_id>')
def delete_match(match_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM matches WHERE Match_id = %s", (match_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/matches')


# ---------- RUN APP ----------
if __name__ == '__main__':
    app.run(debug=True, port=5001)
