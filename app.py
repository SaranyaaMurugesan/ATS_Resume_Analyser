import streamlit as st
from resume_parser import extract_text_from_pdf, extract_text_from_docx
from skill_extractor import extract_skills
from ats_score import calculate_ats_score
from visualization import plot_skill_distribution, plot_ats_score_gauge

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
        font-family: 'Inter', sans-serif;
    }
    h1, h2, h3 {
        color: #1e3a8a;
    }
    .stButton>button {
        background-color: #1e3a8a;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        border: none;
    }
    .stButton>button:hover {
        background-color: #1e40af;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        color: white;
    }
    .stAlert {
        border-radius: 8px;
    }
    div[data-testid="stMetricValue"] {
        color: #1e3a8a;
    }
</style>
""", unsafe_allow_html=True)

st.title("🚀 AI Resume Analyzer")
st.markdown("**Optimize your resume for Applicant Tracking Systems (ATS) and discover your competitive edge.**")
st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.header("1. Upload Resume")
    uploaded_file = st.file_uploader("Upload your resume in PDF or DOCX format", type=["pdf", "docx"])

with col2:
    st.header("2. Target Job Description")
    job_description = st.text_area("Paste Job Description (Optional)", height=150, placeholder="Paste the specific job description here to check keyword matching and missing skills...")

if st.button("Analyze Resume", use_container_width=True):
    if uploaded_file is not None:
        with st.spinner("Analyzing resume and extracting insights..."):
            file_extension = uploaded_file.name.split('.')[-1].lower()
            if file_extension == 'pdf':
                resume_text = extract_text_from_pdf(uploaded_file)
            elif file_extension == 'docx':
                resume_text = extract_text_from_docx(uploaded_file)
            else:
                st.error("Unsupported file format!")
                st.stop()
                
            if not resume_text.strip():
                st.error("Could not extract text from the uploaded file. Please ensure it is a valid document.")
                st.stop()
                
            extracted_skills = extract_skills(resume_text)
            
            score, feedback, match_percentage, missing_skills = calculate_ats_score(resume_text, extracted_skills, job_description)
            
            st.success("Resume Analysis Complete!")
            
            st.markdown("---")
            st.header("📊 Interactive Dashboard")
            
            dash_col1, dash_col2 = st.columns([1, 1])
            
            with dash_col1:
                st.plotly_chart(plot_ats_score_gauge(score), use_container_width=True)
                
            with dash_col2:
                st.plotly_chart(plot_skill_distribution(extracted_skills), use_container_width=True)
                
            st.markdown("---")
            st.header("💡 Resume Insights & Suggestions")
            
            s_col1, s_col2 = st.columns([1, 1])
            with s_col1:
                st.subheader("🛠️ Extracted Skills")
                has_skills = False
                for category, skills in extracted_skills.items():
                    if skills:
                        has_skills = True
                        st.markdown(f"**{category}:** " + ", ".join([f"`{s}`" for s in skills]))
                if not has_skills:
                    st.warning("No technical or soft skills detected. Consider rewriting your resume to include relevant industry keywords.")
                        
            with s_col2:
                st.subheader("📈 ATS Feedback")
                for item in feedback:
                    if "Moderate" in item or "Low" in item or "Missing" in item or "too short" in item:
                        st.warning(item)
                    else:
                        st.success(item)
                    
            if job_description:
                st.markdown("---")
                st.header("🎯 Job Match Analysis")
                st.metric("Keyword Match Score", f"{match_percentage}%")
                
                if missing_skills:
                    st.warning(f"**Suggested Skills to Add:** " + ", ".join([f"`{s}`" for s in missing_skills]))
                    st.info("Consider learning or adding these missing skills to your resume to improve your alignment with the job description.")
                elif match_percentage > 0:
                    st.success("Great job! Your resume covers the key technical skills required for this job.")
                else:
                    st.info("No recognizable technical overlap found. Ensure the job description has clear technical requirements.")
                    
    else:
        st.warning("Please upload a resume to begin analysis.")
