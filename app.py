from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>🐝 مرحباً بك في تطبيق نحل الأنصار</h1>
    <p>تطبيق رفع الصور والكتابة عليها قريباً إن شاء الله 🚀</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
