Smart Factory AI Detection & Live Dashboard System








📌 Project Overview

The Smart Factory AI Detection System is an AI-powered industrial monitoring solution designed to detect, count, and analyze objects in real-time using computer vision.

This project simulates a smart manufacturing environment where products (e.g., bottles) are automatically detected and monitored using YOLOv8. After detection, the system generates:

📊 Excel Dashboard (Bar Chart & Pie Chart)

🌐 Live Streamlit Web Dashboard

📈 Detection Summary Report

🎯 Key Features

✔ Real-time Object Detection using YOLOv8
✔ Live Camera / Video Processing
✔ Automatic Object Counting
✔ Excel Dashboard Generation (factory_dashboard.xlsx)
✔ Bar Chart & Pie Chart Visualization
✔ Streamlit Live Analytics Dashboard
✔ Detection Summary Output

🛠️ Technologies Used

Python

OpenCV

Ultralytics YOLOv8

Pandas

Matplotlib

OpenPyXL

NumPy

Streamlit

Git & GitHub

🧠 How It Works

1️⃣ The system captures live video or processes recorded footage.
2️⃣ YOLOv8 detects objects frame-by-frame.
3️⃣ Each detected object is counted automatically.
4️⃣ After stopping the system:

Detection summary is displayed.

Excel dashboard file is generated.

Bar & Pie charts are created automatically.
5️⃣ Streamlit displays live analytics in a web dashboard.

📊 Streamlit Live Dashboard
🔹 Detection Summary

🔹 Bar Chart Visualization

🔹 Pie Chart Analysis

🔹 Live Detection Screen

📂 Project Structure
Smart-Factory-AI-Detection/
│
├── smart_factory.py          # Object detection & counting
├── app.py                    # Streamlit dashboard
├── factory_dashboard.xlsx    # Auto-generated Excel report
├── requirements.txt          # Required libraries
├── images/                   # Dashboard screenshots
├── README.md
└── .gitignore
⚙️ Installation Guide
1️⃣ Clone Repository
git clone https://github.com/yourusername/Smart-Factory-AI-Detection.git
cd Smart-Factory-AI-Detection
2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ How to Run the Project
Run Object Detection
python smart_factory.py

After stopping detection, Excel dashboard will be generated automatically.

Run Streamlit Dashboard
streamlit run app.py

Open in browser:

http://localhost:8501
📈 Output Example

Total Objects Detected

Correct vs Incorrect Count

Bar Chart Visualization

Pie Chart Visualization

Exported Excel Dashboard

🚀 Future Improvements

Flask / FastAPI Web Deployment

Cloud Deployment (AWS / Azure)

Database Integration

Real Factory CCTV Integration

Model Performance Optimization

Multi-object Production Line Monitoring

💼 Skills Demonstrated

Computer Vision

Real-Time AI Systems

Data Visualization

Dashboard Development

Project Structuring

Git Version Control
