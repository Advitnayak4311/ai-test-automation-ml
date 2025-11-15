📌 AI-Driven Test Case Generation with Automation \& Machine Learning

👨‍💻 Internship Project — Advit (Addu)



This project demonstrates how user interaction logs + machine learning + automated UI tests can be used to prioritize high-risk test cases.



🚀 Features

✔️ 1. Web App (Flask)



Simple demo app with two buttons:



btn1



btn2



✔️ 2. Interaction Logging (JavaScript → Flask)



Every click is logged automatically in JSON to:



logs/interactions.log



✔️ 3. Automated UI Testing (Selenium)



Selenium script opens browser automatically and:



Clicks btn1



Clicks btn2



This simulates real user activity.



✔️ 4. Machine Learning Analysis (KMeans)



analyze.py analyzes your logs and determines:



Which button is High-Risk (most used)



Which ones are Low-Risk



Actual output from my project:



--- AI Test Case Prioritization ---

&nbsp; button  clicks risk\_level

0   btn1      13       High

1   btn2       5        Low

2              2        Low



✔️ 5. Test Case Prioritization



The high-risk button (btn1) should receive:



More test automation



More coverage



More priority in QA



📂 Project Structure

simple-ai-testim/

├── app.py

├── auto\_test.py

├── analyze.py

├── logs/

│   └── interactions.log

├── templates/

│   └── index.html

├── static/

│   └── event-logger.js

└── requirements.txt



▶️ How to Run

1️⃣ Start virtual environment

.\\venv\\Scripts\\activate



2️⃣ Run the Flask app

python app.py



3️⃣ Run automated UI test

python auto\_test.py



4️⃣ Run ML analysis

python analyze.py



📊 Technologies Used



Python



Flask



JavaScript



Selenium



Pandas



scikit-learn



ChromeDriver



JSON Logs



🎯 Outcome



A complete AI-driven testing pipeline that:



Logs real-time user interactions



Automates UI behavior



Uses ML to find high-risk UI areas



Prioritizes test cases automatically



🏁 Conclusion



This project successfully fulfills the requirements of the “AI-Driven Test Case Generation with Testim and ML” internship task.

