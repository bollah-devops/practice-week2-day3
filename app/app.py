
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <div style="font-family: Arial; text-align: center; padding: 50px;">
        <h1 style="color: #2c3e50;">Welcome to My Portfolio</h1>
        <p>DevOps Engineer | Cloud Enthusiast | Automation Builder</p>

        <a href="/projects" style="margin: 10px;">Projects</a>
        <a href="/contact" style="margin: 10px;">Contact</a>
    </div>
    """

@app.route("/projects")
def projects():
    return """
    <div style="font-family: Arial; padding: 40px;">
        <h1 style="color: #27ae60;">My Projects</h1>

        <ul>
            <li>Terraform AWS Infrastructure</li>
            <li>Flask Blog Platform</li>
            <li>Jenkins CI/CD Pipeline</li>
            <li>Dockerized Portfolio Application</li>
        </ul>

        <a href="/">Back Home</a>
    </div>
    """

@app.route("/contact")
def contact():
    return """
    <div style="font-family: Arial; padding: 40px;">
        <h1 style="color: #2980b9;">Contact Me</h1>

        <p>Email: yourname@example.com</p>
        <p>LinkedIn: linkedin.com/in/yourprofile</p>
        <p>GitHub: github.com/yourusername</p>

        <a href="/">Back Home</a>
    </div>
    """

@app.route("/health")
def health():
    return jsonify({
        "healthy": True,
        "status": "UP"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
