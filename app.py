from flask import Flask, jsonify, render_template
import oracledb

# الاتصال بقاعدة البيانات
connection = oracledb.connect(
    user="dataman",
    password="Mm332211",
    dsn="dbm0-scan1:1521/register"
)

app = Flask(__name__)

# ------------------ الصفحات الرئيسية ------------------

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/entity/admission")
def admission():
    return render_template("admission/admission.html")

@app.route("/entity/admission/health")
def admission_health():
    return render_template("admission/health.html")

@app.route("/entity/admission/scientific")
def admission_scientific():
    return render_template("admission/scientific.html")

@app.route("/entity/admission/theoretical")
def admission_theoretical():
    return render_template("admission/theoretical.html")

@app.route("/entity/quality")
def quality():
    return render_template("quality.html")

@app.route("/entity/libraries")
def libraries():
    return render_template("libraries.html")

@app.route("/entity/students-affairs")
def students_affairs():
    return render_template("students-affairs.html")

@app.route("/entity/research")
def research():
    return render_template("research.html")

@app.route("/entity/assessment-center")
def assessment_center():
    return render_template("assessment-center.html")

@app.route("/entity/hr")
def hr():
    return render_template("hr.html")

@app.route("/entity/planning")
def planning():
    return render_template("planning.html")

@app.route("/entity/it")
def it():
    return render_template("it.html")

# ------------------ مؤشرات الكليات الصحية ------------------

@app.route("/api/indicators/medical_ratio")
def medical_ratio():
    return fetch_ratio("Alkhudhayr.vw_utit_cov_no_stu_and_ins_210")

@app.route("/api/indicators/pharmacy_ratio")
def pharmacy_ratio():
    return fetch_ratio("Alkhudhayr.vw_utit_cov_no_stu_and_ins_4351")

@app.route("/api/indicators/nursing_ratio")
def nursing_ratio():
    return fetch_ratio("Alkhudhayr.vw_utit_cov_no_stu_and_ins_4512")

@app.route("/api/indicators/labs_ratio")
def labs_ratio():
    return fetch_ratio("Alkhudhayr.vw_utit_cov_no_stu_and_ins_40")

@app.route("/api/indicators/therapy_ratio")
def therapy_ratio():
    return fetch_ratio("Alkhudhayr.vw_utit_cov_no_stu_and_ins_4350")

# دالة عامة لجلب البيانات من أي جدول
def fetch_ratio(table_name):
    try:
        cursor = connection.cursor()
        cursor.execute(f"""
            SELECT STUDENT_COUNT, EMPLOYEE_COUNT
            FROM {table_name}
        """)
        result = cursor.fetchone()
        if result:
            students, instructors = result
            ratio = round(students / instructors, 2) if instructors else 0
            return jsonify({
                "num_students": students,
                "num_instructors": instructors,
                "ratio": ratio
            })
        else:
            return jsonify({"error": "No data found"}), 404
    except Exception as e:
        print("❌ Error in fetch_ratio:", e)
        return jsonify({"error": str(e)}), 500

# ------------------ صفحة الخطأ 404 ------------------

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

# ------------------ تشغيل التطبيق ------------------

if __name__ == "__main__":
    app.run(debug=True)
