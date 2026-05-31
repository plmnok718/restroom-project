from flask import Flask, request, redirect
import datetime

app = Flask(__name__)

# 학생 DB
students = {
    "20262325": "이현아",
    "20261349": "권채린",
    "20262378": "김도희",
    "20261834": "장금송",
    "20261828": "강동환"
}

# 이용 기록
users = []

# 사용자 번호 생성용
user_id_counter = 1


def render_page():
    html = """
    <html>
    <head>
        <meta charset="utf-8">
        <title>휴게실 이용 관리 시스템</title>
    </head>

    <body style="text-align:center; font-family:sans-serif;">

        <h1>휴게실 이용 관리 시스템</h1>

        <h3>🧑‍🎓 학번 입력</h3>

        <form method="POST" action="/checkin">
            <input name="studentId" placeholder="학번 입력">
            <br><br>
            <button type="submit">입장</button>
        </form>

        <hr>

        <h3>🧾 이용 기록</h3>
    """

    for u in users:

        status = "✅ 정상 이용" if u["photo"] else "⚠️ 사진 미제출"

        html += f"""
        <div style="border:1px solid gray; padding:10px; margin:10px;">

            <b>{u['name']}</b> ({u['studentId']})<br>
            입장시간: {u['time']}<br>
            상태: {status}

            <br><br>

            <form method="POST"
                  action="/upload/{u['id']}"
                  enctype="multipart/form-data">

                <input type="file" name="photo">

                <button type="submit">
                    정리 인증
                </button>

            </form>

        </div>
        """

    html += """
    </body>
    </html>
    """

    return html


@app.route("/")
def home():
    return render_page()


# 입장 처리
@app.route("/checkin", methods=["POST"])
def checkin():

    global user_id_counter

    studentId = request.form.get("studentId")

    if studentId in students:
        name = students[studentId]
    else:
        name = "등록되지 않은 사용자"

    users.append({
        "id": user_id_counter,
        "studentId": studentId,
        "name": name,
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "photo": False
    })

    user_id_counter += 1

    return redirect("/")


# 사용자별 사진 업로드
@app.route("/upload/<int:user_id>", methods=["POST"])
def upload(user_id):

    file = request.files.get("photo")

    if file and file.filename != "":

        for user in users:
            if user["id"] == user_id:
                user["photo"] = True
                break

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)