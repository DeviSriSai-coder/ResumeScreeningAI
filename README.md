🤖 ResumeScreeningAI

AI-Powered Resume Screening and Job Matching System

ResumeScreeningAI is an AI-powered application designed to analyze resumes against job descriptions and help candidates understand how well their skills and qualifications match a particular job role.

The application uses Python, Streamlit, and Google Gemini AI to provide resume analysis, skill gap identification, and personalized improvement suggestions.

✨ Features

- PDF Resume Upload: Upload your resume in PDF format.
- ATS Match Score: Calculate a resume match score against a given job description.
- Missing Skills Detection: Identify important skills that are missing from the resume.
- Resume Preview: Extract and display resume text.
- AI-Powered Feedback: Generate feedback using Google Gemini AI.
- Resume Improvement Suggestions: Receive recommendations to improve your resume.
- Interview Preparation Tips: Get suggestions to prepare for interviews based on the job description.

🛠️ Technologies Used

Technology| Purpose
Python| Backend programming
Streamlit| Web application interface
Google Gemini AI| AI-powered resume feedback
PDFPlumber| PDF text extraction
Scikit-learn| Text matching and analysis
Python Dotenv| Environment variable management

📁 Project Structure

ResumeScreeningAI/
│
├── app.py
├── utils.py
├── gemini_helper.py
├── test.py
├── gemini_test.py
├── feedback_test.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/DeviSriSai-coder/ResumeScreeningAI.git

2. Navigate to the project directory

cd ResumeScreeningAI

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

For Windows:

venv\Scripts\activate

For macOS/Linux:

source venv/bin/activate

5. Install dependencies

pip install -r requirements.txt

6. Configure Gemini API Key

Create a ".env" file in the project directory and add:

GEMINI_API_KEY=your_gemini_api_key

Replace "your_gemini_api_key" with your own Google Gemini API key.

Never share or upload your API key publicly.

7. Run the application

streamlit run app.py

The application will open in your browser.

🚀 How to Use

1. Open the ResumeScreeningAI application.
2. Upload your resume in PDF format.
3. Paste the job description into the text area.
4. Click the Analyze Resume button.
5. View your ATS match score.
6. Check the missing skills.
7. Review the extracted resume text.
8. Read AI-generated feedback and improvement suggestions.

🔮 Future Enhancements

- Support for DOCX resume uploads.
- Advanced semantic resume matching.
- Improved ATS scoring techniques.
- Multiple resume comparison.
- Job recommendations based on candidate profiles.
- Downloadable resume analysis reports.
- Enhanced user interface and dashboard.

🎯 Project Objective

The main objective of this project is to simplify resume evaluation and help job seekers identify skill gaps, improve their resumes, and prepare more effectively for job opportunities.

👩‍💻 Author

Devi Sri Sai

GitHub: "DeviSriSai-coder" (https://github.com/DeviSriSai-coder)

---

⭐ If you find this project useful, consider giving the repository a star!
