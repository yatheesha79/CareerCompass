from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)

app.secret_key = "careercompass_secret_key"


# ---------------- DATABASE ----------------


# ---------------- DATABASE ----------------

def create_database():

    conn = sqlite3.connect("careercompass.db")

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        email TEXT UNIQUE,
        password TEXT,
        career_goal TEXT
    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS certificates(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        certificate_name TEXT
    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS progress(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        skill_name TEXT,
        status TEXT,
        UNIQUE(user_id, skill_name)
    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projects(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        project_name TEXT,
        technology TEXT,
        status TEXT
    )
    """)



    conn.commit()

    conn.close()



create_database()

# ---------------- HOME ----------------


@app.route("/")
def home():

    return render_template("index.html")



@app.route("/careers")
def careers():

    return render_template("careers.html")



# ---------------- CAREER DATA ----------------


career_data = {


"software-engineer": {

    "name": "Software Engineer 💻",

    "about": "Software Engineers design, develop and maintain software applications.",

    "salary": "Approx ₹5-15 LPA",

    "demand": "High demand in IT companies, startups and product-based companies.",

    "scope": [
        "Web Applications",
        "Mobile Applications",
        "Cloud Systems",
        "Software Products"
    ],

    "skills": [
        "Programming",
        "Data Structures",
        "Algorithms",
        "OOP Concepts",
        "DBMS",
        "Web Development"
    ],

    "roadmap": [
        "Learn Programming",
        "Master DSA",
        "Learn OOP",
        "Learn DBMS",
        "Build Projects",
        "Internship",
        "Placement"
    ],

    "resources": [
        "Java / Python Courses",
        "LeetCode Practice",
        "GitHub Projects",
        "Web Development Tutorials"
    ]

},



"ai-engineer": {

    "name": "AI Engineer 🤖",

    "about": "AI Engineers build intelligent systems using Artificial Intelligence and Machine Learning.",

    "salary": "Approx ₹8-20 LPA",

    "demand": "High demand in Artificial Intelligence, automation and technology industries.",

    "scope": [
        "Healthcare AI",
        "Robotics",
        "Automation",
        "Natural Language Processing"
    ],

    "skills": [
        "Python",
        "Mathematics",
        "Statistics",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "Projects"
    ],

    "roadmap": [
        "Learn Python",
        "Master Data Structures",
        "Learn Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Build AI Projects",
        "Internship",
        "Placement"
    ],

    "resources": [
        "Python Documentation",
        "Machine Learning Courses",
        "Kaggle Datasets",
        "Deep Learning Tutorials"
    ]

},



"data-scientist": {

    "name": "Data Scientist 📊",

    "about": "Data Scientists analyze large datasets and build models to solve business problems.",

    "salary": "Approx ₹8-18 LPA",

    "demand": "Growing demand in data-driven companies.",

    "scope": [
        "Business Analytics",
        "Artificial Intelligence",
        "Predictive Systems",
        "Research"
    ],

    "skills": [
        "Python",
        "Statistics",
        "SQL",
        "Machine Learning",
        "Data Visualization"
    ],

    "roadmap": [
        "Learn Python",
        "Learn Statistics",
        "Master SQL",
        "Machine Learning",
        "Data Analysis",
        "Projects",
        "Internship",
        "Placement"
    ],

    "resources": [
        "Python Data Science Courses",
        "SQL Practice Platforms",
        "Kaggle",
        "Data Visualization Tutorials"
    ]

},
"cloud-engineer": {

    "name": "Cloud Engineer ☁️",

    "about": "Cloud Engineers design, deploy and manage cloud infrastructure and services.",

    "salary": "Approx ₹6-18 LPA",

    "demand": "High demand because companies are moving their applications to cloud platforms.",

    "scope": [
        "Cloud Computing",
        "Cloud Security",
        "DevOps",
        "Enterprise Infrastructure"
    ],

    "skills": [
        "AWS",
        "Azure",
        "Linux",
        "Networking",
        "Cloud Security"
    ],

    "roadmap": [
        "Learn Linux Basics",
        "Understand Networking",
        "Learn Cloud Fundamentals",
        "Master AWS/Azure",
        "Build Cloud Projects",
        "Get Certifications",
        "Placement"
    ],

    "resources": [
        "AWS Documentation",
        "Cloud Labs",
        "Linux Tutorials",
        "Cloud Certification Courses"
    ]

},



"cybersecurity-engineer": {

    "name": "Cybersecurity Engineer 🔐",

    "about": "Cybersecurity Engineers protect applications, networks and systems from security threats.",

    "salary": "Approx ₹6-20 LPA",

    "demand": "Increasing demand because organizations need better security protection.",

    "scope": [
        "Network Security",
        "Ethical Hacking",
        "Security Operations",
        "Cyber Defense"
    ],

    "skills": [
        "Networking",
        "Linux",
        "Security Concepts",
        "Ethical Hacking",
        "Cryptography"
    ],

    "roadmap": [
        "Learn Networking",
        "Learn Linux",
        "Understand Security Basics",
        "Learn Ethical Hacking",
        "Practice Security Tools",
        "Build Security Projects",
        "Placement"
    ],

    "resources": [
        "Cyber Security Courses",
        "Security Labs",
        "Networking Tutorials",
        "Ethical Hacking Resources"
    ]

},



"devops-engineer": {

    "name": "DevOps Engineer ⚙️",

    "about": "DevOps Engineers automate software development, testing and deployment processes.",

    "salary": "Approx ₹7-18 LPA",

    "demand": "Strong demand in software companies for automation and faster delivery.",

    "scope": [
        "Automation",
        "Cloud Deployment",
        "Continuous Integration",
        "Software Delivery"
    ],

    "skills": [
        "Linux",
        "Git",
        "Docker",
        "CI/CD",
        "Cloud"
    ],

    "roadmap": [
        "Learn Linux",
        "Learn Git",
        "Learn Scripting",
        "Understand Docker",
        "Learn Cloud",
        "Practice CI/CD",
        "Placement"
    ],

    "resources": [
        "Git Documentation",
        "Docker Tutorials",
        "CI/CD Courses",
        "Cloud Resources"
    ]

},

}# ---------------- CAREER DETAILS ----------------


@app.route("/career/<name>")
def career_detail(name):

    career = career_data.get(name)

    return render_template(
        "career_detail.html",
        career=career
    )




# ---------------- REGISTER ----------------


@app.route("/register", methods=["GET","POST"])
def register():


    if request.method == "POST":


        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        career_goal = request.form["career_goal"]



        conn = sqlite3.connect("careercompass.db")

        cursor = conn.cursor()



        cursor.execute(
            """
            INSERT INTO users(username,email,password,career_goal)
            VALUES(?,?,?,?)
            """,
            (
                username,
                email,
                password,
                career_goal
            )
        )



        conn.commit()

        conn.close()



        return redirect("/login")



    return render_template("register.html")






# ---------------- LOGIN ----------------



@app.route("/login", methods=["GET","POST"])
def login():


    if request.method == "POST":


        email = request.form["email"]

        password = request.form["password"]



        conn = sqlite3.connect("careercompass.db")

        cursor = conn.cursor()



        cursor.execute(
            """
            SELECT * FROM users
            WHERE email=? AND password=?
            """,
            (
                email,
                password
            )
        )



        user = cursor.fetchone()



        conn.close()



        if user:


            session["username"] = user[1]

            session["career_goal"] = user[4]


            return redirect("/dashboard")



    return render_template("login.html")







# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():

    if "username" not in session:

        return redirect("/login")


    conn = sqlite3.connect("careercompass.db")

    cursor = conn.cursor()



    # Get certificates

    cursor.execute(
        """
        SELECT certificate_name
        FROM certificates
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )


    certificates = cursor.fetchall()



    # Get projects

    cursor.execute(
        """
        SELECT project_name, technology, status
        FROM projects
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )


    projects = cursor.fetchall()



    # Get skills progress

    cursor.execute(
        """
        SELECT skill_name,status
        FROM progress
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )


    progress = cursor.fetchall()



    conn.close()



    total = len(progress)

    completed = 0



    for item in progress:

        if item[1] == "Completed":

            completed += 1



    if total == 0:

        percentage = 0

    else:

        percentage = int((completed / total) * 100)



    # Placement Readiness Calculation

    skills_score = percentage

    projects_score = 50

    resume_score = 70

    communication_score = 50



    overall_score = int(
        (
            skills_score +
            projects_score +
            resume_score +
            communication_score
        ) / 4
    )



    return render_template(
        "dashboard.html",
        username=session["username"],
        career_goal=session["career_goal"],
        progress=progress,
        percentage=percentage,
        skills_score=skills_score,
        projects_score=projects_score,
        resume_score=resume_score,
        communication_score=communication_score,
        overall_score=overall_score,
        certificates=certificates,
        projects=projects
    )



    # ---------------- PROGRESS TRACKER ----------------


@app.route("/progress", methods=["GET","POST"])
def progress():

    if "username" not in session:

        return redirect("/login")


    conn = sqlite3.connect("careercompass.db")

    cursor = conn.cursor()



    if request.method == "POST":

        skill = request.form["skill"]

        status = request.form["status"]


        cursor.execute(
            """
            SELECT * FROM progress
            WHERE user_id=? AND skill_name=?
            """,
            (
                session["username"],
                skill
            )
        )


        existing = cursor.fetchone()



        if existing:

            cursor.execute(
                """
                UPDATE progress
                SET status=?
                WHERE user_id=? AND skill_name=?
                """,
                (
                    status,
                    session["username"],
                    skill
                )
            )


        else:

            cursor.execute(
                """
                INSERT INTO progress(user_id, skill_name, status)
                VALUES(?,?,?)
                """,
                (
                    session["username"],
                    skill,
                    status
                )
            )


        conn.commit()



    cursor.execute(
        """
        SELECT skill_name,status
        FROM progress
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )


    data = cursor.fetchall()


    conn.close()



    return render_template(
        "progress.html",
        progress=data
    )




# ---------------- LOGOUT ----------------



@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")






# ---------------- START APP ----------------
@app.route("/certificates", methods=["GET","POST"])
def certificates():

    if "username" not in session:
        return redirect("/login")

    conn = sqlite3.connect("careercompass.db")

    cursor = conn.cursor()

    if request.method == "POST":

        certificate = request.form["certificate"]

        cursor.execute(
            """
            INSERT INTO certificates(user_id, certificate_name)
            VALUES(?,?)
            """,
            (
                session["username"],
                certificate
            )
        )

        conn.commit()


    cursor.execute(
        """
        SELECT certificate_name
        FROM certificates
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )

    certificates = cursor.fetchall()

    conn.close()

    return render_template(
        "certificates.html",
        certificates=certificates
    )
@app.route("/projects", methods=["GET","POST"])
def projects():

    if "username" not in session:

        return redirect("/login")


    conn = sqlite3.connect("careercompass.db")

    cursor = conn.cursor()



    if request.method == "POST":

        project_name = request.form["project_name"]

        technology = request.form["technology"]

        status = request.form["status"]



        cursor.execute(
            """
            INSERT INTO projects(user_id, project_name, technology, status)
            VALUES(?,?,?,?)
            """,
            (
                session["username"],
                project_name,
                technology,
                status
            )
        )


        conn.commit()



    cursor.execute(
        """
        SELECT project_name, technology, status
        FROM projects
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )


    projects = cursor.fetchall()


    conn.close()



    return render_template(
        "projects.html",
        projects=projects
    )

# ---------------- AI CAREER MENTOR ----------------

# ---------------- AI CAREER MENTOR ----------------
@app.route("/ai-mentor")
def ai_mentor():

    if "username" not in session:
        return redirect("/login")


    conn = sqlite3.connect("careercompass.db")

    cursor = conn.cursor()



    # Get skills

    cursor.execute(
        """
        SELECT skill_name,status
        FROM progress
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )

    skills = cursor.fetchall()



    # Get projects

    cursor.execute(
        """
        SELECT project_name,technology,status
        FROM projects
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )

    projects = cursor.fetchall()



    # Get certificates

    cursor.execute(
        """
        SELECT certificate_name
        FROM certificates
        WHERE user_id=?
        """,
        (
            session["username"],
        )
    )

    certificates = cursor.fetchall()


    conn.close()



    career = session["career_goal"]



    completed_skills = []

    learning_skills = []



    for skill in skills:

        if skill[1] == "Completed":

            completed_skills.append(skill[0])

        else:

            learning_skills.append(skill[0])




    # Skill score

    skill_count = len(completed_skills)



    if skill_count >= 5:

        level = "Advanced Level 🔥"

    elif skill_count >= 3:

        level = "Intermediate Level 🚀"

    else:

        level = "Beginner Level 🌱"





    advice = {

        "career": career,

        "level": level,

        "strengths": completed_skills,

        "missing": [],

        "roadmap": [],

        "projects": [],

        "message": ""

    }





    # AI Engineer recommendations

    if "AI" in career:



        required = [

            "Python",
            "Machine Learning",
            "Deep Learning",
            "Statistics",
            "SQL"
        ]



        advice["missing"] = [

            item for item in required

            if item.lower() not in 
            [x.lower() for x in completed_skills]

        ]



        advice["roadmap"] = [

            "Strengthen Python fundamentals",

            "Learn Machine Learning algorithms",

            "Practice datasets using Kaggle",

            "Build AI projects",

            "Learn Deep Learning",

            "Apply for AI internships"

        ]



        advice["projects"] = [

            "AI Chatbot",

            "Recommendation System",

            "Image Recognition System"

        ]






    # Software Engineer recommendations


    elif "Software" in career:



        required = [

            "Java",

            "DSA",

            "DBMS",

            "Web Development",

            "System Design"

        ]



        advice["missing"] = [

            item for item in required

            if item.lower() not in 
            [x.lower() for x in completed_skills]

        ]



        advice["roadmap"] = [

            "Master Data Structures",

            "Improve OOP Concepts",

            "Learn Backend Development",

            "Build Full Stack Projects",

            "Practice Coding Interviews"

        ]



        advice["projects"] = [

            "Full Stack Web Application",

            "REST API",

            "E-Commerce Application"

        ]






    else:



        advice["missing"] = [

            "Core Skills",

            "Projects",

            "Industry Knowledge"

        ]



        advice["roadmap"] = [

            "Learn Fundamentals",

            "Build Projects",

            "Earn Certifications"

        ]



        advice["projects"] = [

            "Portfolio Project",

            "Real World Application"

        ]





    # Personal message

    if len(projects) == 0:

        advice["message"] = (
            "You should build projects to improve your placement readiness."
        )

    elif len(certificates) == 0:

        advice["message"] = (
            "Add certifications to strengthen your profile."
        )

    else:

        advice["message"] = (
            "Good progress! Keep improving your skills."
        )





    return render_template(
        "ai_mentor.html",
        advice=advice,
        skills=skills,
        projects=projects,
        certificates=certificates
    )

if __name__ == "__main__":
    app.run(debug=True)
