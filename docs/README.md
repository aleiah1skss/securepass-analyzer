# 🔐 SecurePass Analyzer

SecurePass Analyzer is a web-based password security analysis tool designed to evaluate password strength using real-world attack models.

## 🌐 Live Demo

👉 https://securepass-analyzer.onrender.com/


## 🚀 Features
- Risk scoring (0–100)
- Entropy estimation
- Crack-time approximation
- Attack vector prediction
- Secure password input (no storage)
- Web-based UI

## 🧠 Security Model
- No password storage
- No logging
- In-memory analysis only
- Secure-by-design

## 🛠 Tech Stack
- Python
- Flask
- zxcvbn
- HTML/CSS

🏢Internal Architecture (Conceptual)

Password Input
     ↓
Validation Layer
     ↓
Pattern Detection
     ↓
Risk Scoring Engine
     ↓
Attack Analysis
     ↓
Human Explanation Output


## ▶️ Run Locally
```bash
pip install -r requirements.txt
python web/app.py


- 🔗 Live App: https://securepass-analyzer.onrender.com/
- 💻 Source Code: https://github.com/aleiah1skss/securepass-analyzer

