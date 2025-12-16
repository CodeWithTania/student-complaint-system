from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory complaint storage
complaints_list = []

# Home route -> login page
@app.route('/')
def home():
    return render_template('login.html')

# Login route
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    # Hardcoded credentials
    if username == "student" and password == "1234":
        return redirect(url_for('student_dashboard'))
    elif username == "admin" and password == "admin":
        return redirect(url_for('admin_dashboard'))
    else:
        return render_template('login.html', error="Invalid credentials")

# Student Dashboard
@app.route('/student_dashboard')
def student_dashboard():
    return render_template('student_dashboard.html', complaints_list=complaints_list)

# Submit Complaint
@app.route('/submit_complaint', methods=['POST'])
def submit_complaint():
    subject = request.form.get('subject')
    description = request.form.get('description')
    complaint_id = len(complaints_list) + 1

    complaints_list.append({
        "id": complaint_id,
        "subject": subject,
        "description": description,
        "status": "Pending",
        "reply": ""
    })
    return redirect(url_for('student_dashboard'))

# Admin Dashboard
@app.route('/admin_dashboard')
def admin_dashboard():
    return render_template('admin_dashboard.html', complaints_list=complaints_list)

# Admin Update Complaint (status + reply)
@app.route('/update_complaint/<int:complaint_id>', methods=['POST'])
def update_complaint(complaint_id):
    status = request.form.get('status')
    reply = request.form.get('reply')

    for complaint in complaints_list:
        if complaint['id'] == complaint_id:
            complaint['status'] = status
            complaint['reply'] = reply
            break
    return redirect(url_for('admin_dashboard'))

# Run Server
if __name__ == '__main__':
    app.run(debug=True)
