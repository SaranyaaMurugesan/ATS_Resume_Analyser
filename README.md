# AI Resume Analyzer 🚀

A professional Applicant Tracking System (ATS) Resume Analyzer built with Python, Streamlit, and NLP (spaCy). This tool helps job seekers optimize their resumes by extracting skills, calculating an ATS compatibility score, matching keywords with job descriptions, and providing actionable feedback.

## Features ✨
- **Resume Parsing:** Extracts text from PDF and DOCX formats.
- **Skill Extraction:** Uses Natural Language Processing (spaCy) to identify skills categorized into Programming Languages, Frameworks, Tools, Databases, and Soft Skills.
- **ATS Score Calculation:** Computes an ATS score based on formatting, section presence, skill matches, and content depth.
- **Keyword Matching:** Compares your resume against a target job description and highlights the match percentage.
- **Skill Gap Analysis:** Recommends missing skills you might want to consider adding to your resume.
- **Interactive Dashboard:** Beautiful, responsive UI with informative charts using Plotly.

## Tech Stack 🛠️
- **Frontend:** Streamlit
- **Backend Languages:** Python
- **NLP:** spaCy
- **Machine Learning / Data Processing:** scikit-learn, Pandas
- **Visualization:** Plotly
- **File Parsing:** pdfplumber, python-docx

## Installation ⚙️

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/resume-analyzer.git
   cd resume-analyzer
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download the spaCy NLP model:**
   (This is handled automatically by the app, but you can install it manually):
   ```bash
   python -m spacy download en_core_web_sm
   ```

## Usage 🚀

1. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. Open your web browser and navigate to the local URL (usually `http://localhost:8501`).
3. Upload your resume (PDF or DOCX).
4. (Optional) Paste the job description you are targeting.
5. Click **Analyze Resume** and examine your dashboard insights!

## Contact Let's Connect 🤝
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## License 📄
This project is licensed under the MIT License.
