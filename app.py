from flask import Flask, request, redirect

app = Flask(__name__)

events = [
    {"id": 1, "title": "Tech Fest 2026", "date": "2026-12-20", "venue": "Main Auditorium", "description": "Coding, Quiz and Gaming"},
    {"id": 2, "title": "Cultural Day", "date": "2026-12-25", "venue": "College Ground", "description": "Dance, Singing and Fashion Show"},
    {"id": 3, "title": "sports day", "date": "2026-12-12", "venue": "ubdt college ground", "description": "Running, Kabaddi, Cricket, Volleyball and Prize Distribution"},
]

registrations = []

STYLE = """
<style>
body { font-family: Arial; background: #f0f2f5; padding: 20px; }
h1 { color: #1a73e8; text-align: center; }
.card { background: white; padding: 15px; margin: 15px auto; max-width: 600px; border-radius: 12px; box-shadow: 0 2px 8px #ccc; }
.btn { background: #1a73e8; color: white; padding: 10px 15px; text-decoration: none; border-radius: 8px; display: inline-block; }
.add-btn { background: #34a853; color: white; padding: 12px; text-decoration: none; border-radius: 8px; }
input, select { padding: 8px; width: 90%; margin: 5px 0; border-radius: 6px; border: 1px solid #ccc; }
button { background: #1a73e8; color: white; padding: 10px 20px; border: none; border-radius: 8px; }
</style>
"""

@app.route('/')
def home():
    html = STYLE + "<h1>🎓 College Event Management System</h1>"
    html += "<center><a class='add-btn' href='/add'>+ Add New Event</a></center>"
    for e in events:
        html += f"<div class='card'><h3>{e['title']}</h3><p>📅 Date: {e['date']} | 📍 Venue: {e['venue']}</p><p>🏆 Sports: {e['description']}</p><a class='btn' href='/register/{e['id']}'>Register Now</a></div>"
    html += f"<center><h3>Total Registrations: {len(registrations)}</h3></center>"
    html += "<center><a class='btn' href='/view_registrations'>👀 See Who Registered</a></center>"
    return html

@app.route('/add', methods=['GET','POST'])
def add_event():
    if request.method == 'POST':
        events.append({"id": len(events)+1, "title": request.form['title'], "date": request.form['date'], "venue": request.form['venue'], "description": request.form['description']})
        return redirect('/')
    return STYLE + """
    <div class='card'><h1>Add New Event</h1>
    <form method='POST'>
    Title: <br><input type='text' name='title' required><br>
    Date: <br><input type='date' name='date' required><br>
    Venue: <br><input type='text' name='venue' required><br>
    Description: <br><input type='text' name='description'><br><br>
    <button type='submit'>Add Event</button></form></div>
    """

@app.route('/register/<int:event_id>', methods=['GET','POST'])
def register(event_id):
    if request.method == 'POST':
        registrations.append({"name": request.form['name'], "usn": request.form['usn'], "event_id": event_id, "sport": request.form.get('sport','-')})
        return STYLE + "<div class='card'><h2>✅ Registered Successfully!</h2><a class='btn' href='/'>Go Home</a></div>"
    return STYLE + """
    <div class='card'><h1>Register for Event</h1>
    <form method='POST'>
    Name: <br><input type='text' name='name' required><br>
    USN: <br><input type='text' name='usn' required><br>
    Select Sport / Category: <br>
    <select name='sport'>
      <option value='Kabaddi'>Kabaddi</option>
      <option value='Cricket'>Cricket</option>
      <option value='Running'>Running</option>
      <option value='Volleyball'>Volleyball</option>
      <option value='General'>General / Other</option>
    </select><br><br>
    <button type='submit'>Register</button></form></div>
    """

@app.route('/view_registrations')
def view_registrations():
    if request.args.get('password')!='abhi143': return 'Admin Only'
    html = STYLE + "<h1>Registered Students List</h1>"
    html += "<center><a class='btn' href='/'>Back to Home</a></center><br>"
    if len(registrations) == 0:
        html += "<center><p>No one registered yet.</p></center>"
    for r in registrations:
        event_name = "Unknown Event"
        for e in events:
            if e['id'] == r['event_id']:
                event_name = e['title']
        html += f"<div class='card'><h3>{r['name']}</h3><p>USN: {r['usn']}</p><p>Event: {event_name}</p><a class='btn' href='/certificate/{r['name']}/{r['usn']}/{event_name}'>Certificate</a></div>"
    return html

@app.route('/certificate/<name>/<usn>/<event>')
def certificate(name, usn, event):
    return f'''
    <html>
    <head><title>Certificate</title></head>
    <body style="text-align:center; font-family:Arial; border:10px solid gold; padding:50px; margin:40px;">
        <h1>Certificate of Participation</h1>
        <h3>This is to certify that</h3>
        <h1 style="color:blue;">{name}</h1>
        <p>USN: {usn}</p>
        <p>has participated in <b>{event}</b></p>
        <p>in College Event</p>
        <br><br>
        <p>Principal Signature __________</p>
        <br>
        <button onclick="window.print()">Download / Print PDF</button>
    </body>
    </html>
    '''

@app.route('/get_certificate', methods=['GET','POST'])
def get_certificate():
    if request.method == 'POST':
        usn = request.form['usn'].strip().lower()
        html = STYLE + "<div class='card'><h2>Your Certificate</h2>"
        found = False
        for r in registrations:
            if r['usn'].lower() == usn:
                found = True
                html += f"<p>{r['name']} - {r['sport']}</p><a class='btn' href='/certificate/{r['name']}/{r['usn']}/{r['sport']}'>Download Certificate</a><br><br>"
        if not found:
            html += "<p>USN not found. Register first.</p>"
        html += "<a class='btn' href='/'>Go Home</a></div>"
        return html
    return STYLE + """<div class='card'><h1>Download Certificate</h1>
    <form method='POST'>Enter Your USN: <br>
    <input type='text' name='usn' required><br><br>
    <button type='submit'>Get Certificate</button></form></div>"""
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)  
