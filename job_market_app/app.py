from flask import Flask, render_template, request, redirect, url_for, session
from flask import jsonify

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Temporary in-memory database
users = {}
skills_storage = {}
applications = []  # Store job applications

@app.route("/")
def home():
    return render_template("login _signup.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]

    if email in users and users[email]["password"] == password:
        session["user"] = email
        return redirect(url_for("dashboard"))
    return "Invalid Login Credentials"

@app.route("/signup", methods=["POST"])
def signup():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    password = request.form["password"]

    users[email] = {"name": name, "phone": phone, "password": password}
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("home"))
    return render_template("dashboard.html")

@app.route("/course-skill")
def course_skill():
    return render_template("course_skill.html")

@app.route("/save-skills", methods=["POST"])
def save_skills():
    data = request.get_json()
    email = session.get("user")

    skills_storage[email] = data
    return jsonify({"message": "Skills saved successfully!"})

@app.route("/apply-job", methods=["POST"])
def apply_job():
    """Handle job application submissions"""
    try:
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        qualification = request.form.get("qualification", "").strip()
        skills = request.form.get("skills", "").strip()
        job_id = request.form.get("jobId", "").strip()
        job_title = request.form.get("jobTitle", "").strip()
        
        # Validate required fields
        if not name or not email:
            return jsonify({"success": False, "message": "Name and email are required"}), 400
        
        # Create application record
        application = {
            "name": name,
            "email": email,
            "qualification": qualification,
            "skills": skills,
            "job_id": job_id,
            "job_title": job_title,
            "user_email": session.get("user"),
            "timestamp": str(__import__('datetime').datetime.now())
        }
        
        # Store in in-memory list
        applications.append(application)
        
        return jsonify({
            "success": True,
            "message": f"Application submitted for {job_title}!",
            "application_id": len(applications)
        }), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route("/view-applications", methods=["GET"])
def view_applications():
    """View all submitted applications (for testing/admin)"""
    user_email = session.get("user")
    user_applications = [app for app in applications if app["user_email"] == user_email]
    return jsonify({"applications": user_applications, "total": len(user_applications)})


if __name__ == "__main__":
    app.run(debug=True)
