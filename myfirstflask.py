from flask import Flask,  flash, redirect, request, render_template, make_response, url_for, jsonify
import json
import sys

app = Flask(__name__)
app.json.ensure_ascii = False   # ให้ jsonify แสดงภาษาไทยได้ตรง ๆ

# ---------------------------------------------------------------
# ข้อมูล CV (แก้ไข/เพิ่มเติมได้ที่นี่ หน้าเว็บจะอัปเดตตามอัตโนมัติ)
# ---------------------------------------------------------------
CV = {
    "name": "Thanapong Intharah",
    "initials": "TI",
    "headline": "Associate Professor of Statistics @ Khon Kaen University | Head of VILab | "
                "Founder, Tensor Mill | Medical Imaging · Computer Vision · Healthcare AI",
    "location": "Khon Kaen, Thailand",
    "photo": "profile.jpg",          # รูปโปรไฟล์ที่ static/profile.jpg (ถ้าไม่มี จะแสดงตัวย่อชื่อแทน)
    "cover": "cover.jpg",            # รูป cover ด้านบนที่ static/cover.jpg
    "affiliations": [
        {"name": "Khon Kaen University", "logo": "KKU", "color": "#8a1538"},
        {"name": "University College London", "logo": "UCL", "color": "#500778"},
    ],
    "contact": {                     # ใส่ข้อมูลติดต่อจริงได้ (ช่องที่ว่างจะไม่แสดง)
        "email": "",
        "website": "",
        "google_scholar": "",
        "github": "",
    },
    "about": [
        "I am an Associate Professor in the Department of Statistics, Faculty of Science, "
        "Khon Kaen University (KKU), where I lead the Visual Intelligence Laboratory (VILab). "
        "My research applies machine learning, computer vision and data science to medical and "
        "healthcare problems.",
        "My work spans medical image analysis, deep learning, healthcare AI, explainable AI (XAI) "
        "and deepfake detection, with active collaborations with UCL, Peking University and "
        "institutions in India. I am also directing SEE-AI (Science Enabled Embodied AI), a new "
        "research centre at KKU.",
        "Outside the university, I founded Tensor Mill Co., Ltd., a company that brings AI and "
        "computer vision to CCTV and healthcare. I teach data mining, data preparation, "
        "generative AI, data visualization and AI prototyping.",
    ],
    "experience": [
        {
            "title": "Associate Professor",
            "org": "Department of Statistics, Faculty of Science, Khon Kaen University",
            "type": "Full-time",
            "period": "2024 – Present",
            "location": "Khon Kaen, Thailand",
            "logo": "KKU", "color": "#8a1538",
            "desc": "Teaching data mining, data preparation, generative AI, data visualization / "
                    "dashboard design and AI prototyping. Research in medical image analysis and "
                    "healthcare AI.",
            "skills": ["Machine Learning", "Data Mining", "Generative AI", "Data Visualization"],
        },
        {
            "title": "Head of Laboratory",
            "org": "Visual Intelligence Laboratory (VILab), Khon Kaen University",
            "type": "Research",
            "period": "Present",
            "location": "Khon Kaen, Thailand",
            "logo": "VI", "color": "#0a66c2",
            "desc": "Leading research in computer vision and deep learning for medical imaging, "
                    "ultrasound AI, explainable AI and deepfake detection.",
            "skills": ["Computer Vision", "Medical Image Analysis", "Deep Learning"],
        },
        {
            "title": "Director",
            "org": "SEE-AI — Science Enabled Embodied AI (research centre)",
            "type": "Research centre (being established)",
            "period": "2026 – Present",
            "location": "Khon Kaen, Thailand",
            "logo": "SEE", "color": "#057642",
            "desc": "Establishing a new research centre on embodied AI for science.",
            "skills": ["Embodied AI", "Robotics", "Research Leadership"],
        },
        {
            "title": "Founder & Director",
            "org": "Tensor Mill Co., Ltd.",
            "type": "Company",
            "period": "Present",
            "location": "Thailand",
            "logo": "TM", "color": "#e16745",
            "desc": "AI and computer vision company applying intelligent video analytics to "
                    "CCTV and healthcare.",
            "skills": ["CCTV Analytics", "Healthcare AI", "Entrepreneurship"],
        },
    ],
    "education": [
        {"school": "University College London (UCL)", "degree": "PhD, Computer Science",
         "period": "2018", "logo": "UCL", "color": "#500778"},
        {"school": "University College London (UCL)", "degree": "MSc, Machine Learning",
         "period": "2013", "logo": "UCL", "color": "#500778"},
        {"school": "Chulalongkorn University", "degree": "MSc, Computer Science",
         "period": "2011", "logo": "CU", "color": "#de5c8e"},
        {"school": "Mahidol University", "degree": "BSc, Mathematics",
         "period": "2003", "logo": "MU", "color": "#1e3a8a"},
    ],
    "skills": [
        "Medical Image Analysis", "Computer Vision", "Deep Learning", "Machine Learning",
        "Healthcare AI", "Explainable AI (XAI)", "Deepfake Detection", "Machine Unlearning",
        "Ultrasound AI", "Data Mining", "Generative AI", "Data Visualization",
    ],
    # TODO: เพิ่มชื่อบทความ / ปี / DOI ได้ใน list นี้
    "publications": [
        {"title": "Research articles in medical AI", "venue": "Artificial Intelligence in Medicine",
         "year": "", "link": ""},
        {"title": "Research articles in computer vision for health", "venue": "PLOS ONE",
         "year": "", "link": ""},
    ],
    "honors": [
        {"title": "Leaders in Innovation Fellowship", "issuer": "Royal Academy of Engineering (UK)",
         "year": "2020"},
    ],
    "courses": ["Data Mining", "Data Preparation", "Generative AI",
                "Data Visualization & Dashboard Design", "AI Prototype"],
    "collaborations": [
        {"name": "University College London", "country": "United Kingdom", "logo": "UCL", "color": "#500778"},
        {"name": "Peking University", "country": "China", "logo": "PKU", "color": "#94070a"},
        {"name": "Research institutions", "country": "India", "logo": "IN", "color": "#f59e0b"},
    ],
}


@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Thanapong"

@app.route("/aiprototype")
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

@app.route("/ThanapongCV")   # หน้า CV แบบ LinkedIn
def thanapongCV():
    return render_template("ThanapongCV.html", cv=CV)

@app.route("/api/ThanapongCV")   # ส่งข้อมูล CV เป็น JSON ให้ JavaScript ดึงไปใช้
def thanapongCV_api():
    return jsonify(CV)

if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5001)#host='localhost' = run on internet ,port=5001
