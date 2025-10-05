
import streamlit as st
import pandas as pd
import json
import re
from io import StringIO
import PyPDF2
from docx import Document
import plotly.graph_objects as go
import plotly.express as px
from difflib import SequenceMatcher
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import requests

# Download NLTK data (only needed first time)
try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
except:
    pass

# Page configuration
st.set_page_config(
    page_title="AI-Powered Resume Skills Analyzer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
::selection {
    background: #ffb347; /* bright orange/yellow highlight */
    color: #0a2540 !important; /* dark blue/navy for strong contrast */
}
::-moz-selection {
    background: #ffb347;
    color: #0a2540 !important;
}
.main-header {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    padding: 2rem;
    border-radius: 10px;
    text-align: center;
    margin-bottom: 2rem;
    color: white;
}

.skill-badge {
    display: inline-block;
    background-color: #e1f5fe;
    color: #01579b;
    padding: 0.3rem 0.8rem;
    margin: 0.2rem;
    border-radius: 20px;
    font-size: 0.9rem;
    border: 1px solid #01579b;
}

.skill-gap-badge {
    display: inline-block;
    background-color: #ffebee;
    color: #c62828;
    padding: 0.3rem 0.8rem;
    margin: 0.2rem;
    border-radius: 20px;
    font-size: 0.9rem;
    border: 1px solid #c62828;
}

.roadmap-section {
    background-color: #f8f9fa;
    padding: 1.5rem;
    border-radius: 8px;
    margin: 1rem 0;
    border-left: 4px solid #667eea;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_skills_database():
    """Load job skills database"""
    try:
        df = pd.read_csv('job_skills_database.csv')
        skills_dict = {}
        for idx, row in df.iterrows():
            # Parse the string representation of list back to actual list
            skills_str = row['required_skills'].strip('[]')
            skills_list = [skill.strip().strip("'")
                           for skill in skills_str.split(',')]
            skills_dict[row['job_role']] = skills_list
        return skills_dict
    except FileNotFoundError:
        # Fallback data if CSV not found
        return {
            'Software Engineer': ['Python', 'JavaScript', 'Git', 'SQL', 'API Development'],
            'Data Scientist': ['Python', 'R', 'Machine Learning', 'Statistics', 'SQL'],
            'Machine Learning Engineer': ['Python', 'TensorFlow', 'PyTorch', 'Machine Learning', 'Docker'],
            'Full Stack Developer': ['JavaScript', 'React', 'Node.js', 'HTML', 'CSS'],
            'DevOps Engineer': ['Docker', 'Kubernetes', 'AWS', 'Linux', 'CI/CD']
        }


@st.cache_data
def load_learning_resources():
    """Load learning resources database"""
    try:
        df = pd.read_csv('learning_resources.csv')
        resources_dict = {}
        for idx, row in df.iterrows():
            courses = json.loads(row['courses'])
            resources_dict[row['skill']] = {
                'courses': courses,
                'documentation': row['documentation'],
                'practice': row['practice']
            }
        return resources_dict
    except:
        # Fallback data
        return {}


def extract_text_from_pdf(uploaded_file):
    """Extract text from PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return ""


def extract_text_from_docx(uploaded_file):
    """Extract text from DOCX file"""
    try:
        doc = Document(uploaded_file)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading DOCX: {str(e)}")
        return ""


def extract_skills_from_resume(resume_text, all_skills):
    """Extract skills from resume text using keyword matching"""
    resume_text_lower = resume_text.lower()
    found_skills = []

    # Clean and tokenize resume text
    try:
        stop_words = set(stopwords.words('english'))
        word_tokens = word_tokenize(resume_text_lower)
        resume_words = [
            word for word in word_tokens if word.isalnum() and word not in stop_words]
    except:
        resume_words = resume_text_lower.split()

    # Check for skills in resume
    for skill in all_skills:
        skill_lower = skill.lower()
        skill_words = skill_lower.split()

        # Direct match
        if skill_lower in resume_text_lower:
            found_skills.append(skill)
        # Word-by-word match for multi-word skills
        elif len(skill_words) > 1:
            if all(word in resume_words for word in skill_words):
                found_skills.append(skill)
        # Single word match
        elif skill_words[0] in resume_words:
            found_skills.append(skill)

    return list(set(found_skills))  # Remove duplicates


def calculate_skill_match_percentage(user_skills, required_skills):
    """Calculate percentage of skill match"""
    if not required_skills:
        return 0

    matching_skills = set(user_skills) & set(required_skills)
    return (len(matching_skills) / len(required_skills)) * 100


def generate_career_roadmap(missing_skills, learning_resources, timeframe="6 months"):
    """Generate a career development roadmap"""
    roadmap = {}

    # Categorize skills by difficulty/type
    beginner_skills = []
    intermediate_skills = []
    advanced_skills = []

    for skill in missing_skills:
        skill_lower = skill.lower()
        if any(keyword in skill_lower for keyword in ['html', 'css', 'git', 'basic']):
            beginner_skills.append(skill)
        elif any(keyword in skill_lower for keyword in ['machine learning', 'ai', 'cloud', 'advanced']):
            advanced_skills.append(skill)
        else:
            intermediate_skills.append(skill)

    # Create timeline
    roadmap['Phase 1 (Months 1-2): Foundation'] = beginner_skills[:
                                                                  3] if beginner_skills else missing_skills[:2]
    roadmap['Phase 2 (Months 3-4): Intermediate'] = intermediate_skills[:
                                                                        3] if intermediate_skills else missing_skills[2:4]
    roadmap['Phase 3 (Months 5-6): Advanced'] = advanced_skills[:
                                                                2] if advanced_skills else missing_skills[4:6]

    return roadmap


def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎯 AI-Powered Resume Skills Analyzer</h1>
        <p>Analyze your resume, identify skill gaps, and get personalized learning roadmaps for your dream job!</p>
    </div>
    """, unsafe_allow_html=True)

    # Load databases
    skills_database = load_skills_database()
    learning_resources = load_learning_resources()

    # Sidebar
    st.sidebar.header("🚀 Get Started")
    st.sidebar.markdown("1. Select your target job role")
    st.sidebar.markdown("2. Upload your resume")
    st.sidebar.markdown("3. Get instant analysis & roadmap")

    # Main interface
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📋 Job Role Selection")
        selected_job = st.selectbox(
            "Select the job role you want to apply for:",
            options=list(skills_database.keys()),
            help="Choose the role that matches your career goals"
        )

        if selected_job:
            required_skills = skills_database[selected_job]
            st.write(f"**Required skills for {selected_job}:**")
            skills_html = "".join(
                [f'<span class="skill-badge">{skill}</span>' for skill in required_skills])
            st.markdown(skills_html, unsafe_allow_html=True)

    with col2:
        st.subheader("📄 Resume Upload")
        uploaded_file = st.file_uploader(
            "Upload your resume",
            type=['pdf', 'docx', 'txt'],
            help="Supports PDF, DOCX, and TXT formats"
        )

    # Analysis section
    if uploaded_file and selected_job:
        st.markdown("---")
        st.subheader("🔍 Skills Analysis")

        # Extract text from uploaded file
        if uploaded_file.type == "application/pdf":
            resume_text = extract_text_from_pdf(uploaded_file)
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            resume_text = extract_text_from_docx(uploaded_file)
        else:
            resume_text = str(uploaded_file.read(), "utf-8")

        if resume_text.strip():
            # Get all unique skills from database
            all_skills = set()
            for skills_list in skills_database.values():
                all_skills.update(skills_list)

            # Extract skills from resume
            user_skills = extract_skills_from_resume(
                resume_text, list(all_skills))
            required_skills = skills_database[selected_job]

            # Calculate matches
            matching_skills = list(set(user_skills) & set(required_skills))
            missing_skills = list(set(required_skills) - set(user_skills))
            match_percentage = calculate_skill_match_percentage(
                user_skills, required_skills)

            # Display results
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Match Percentage", f"{match_percentage:.1f}%")
            with col2:
                st.metric("Matching Skills", len(matching_skills))
            with col3:
                st.metric("Skills to Learn", len(missing_skills))

            # Skills breakdown
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("✅ Your Matching Skills")
                if matching_skills:
                    matching_html = "".join(
                        [f'<span class="skill-badge">{skill}</span>' for skill in matching_skills])
                    st.markdown(matching_html, unsafe_allow_html=True)
                else:
                    st.write(
                        "No matching skills found. Consider learning the required skills.")

            with col2:
                st.subheader("❌ Skills Gap")
                if missing_skills:
                    missing_html = "".join(
                        [f'<span class="skill-gap-badge">{skill}</span>' for skill in missing_skills])
                    st.markdown(missing_html, unsafe_allow_html=True)
                else:
                    st.write("🎉 You have all required skills!")

            # Visualization
            if matching_skills or missing_skills:
                st.subheader("📊 Skills Analysis Visualization")

                # Create pie chart
                fig = go.Figure(data=[go.Pie(
                    labels=['Matching Skills', 'Missing Skills'],
                    values=[len(matching_skills), len(missing_skills)],
                    hole=.3,
                    # <-- correct usage
                    marker=dict(colors=['#4CAF50', '#FF5722'])
                )])

                fig.update_layout(
                    title="Skills Gap Analysis",
                    showlegend=True,
                    height=400
                )

                st.plotly_chart(fig, use_container_width=True)

            # Learning Roadmap
            if missing_skills:
                st.markdown("---")
                st.subheader("🗺️ Personalized Learning Roadmap")

                roadmap = generate_career_roadmap(
                    missing_skills, learning_resources)

                for phase, skills in roadmap.items():
                    if skills:
                        st.markdown(f"""
                        <div class="roadmap-section">
                            <h4>{phase}</h4>
                            <p><strong>Skills to focus on:</strong> {", ".join(skills[:3])}</p>
                        </div>
                        """, unsafe_allow_html=True)

                # Learning Resources
                st.subheader("📚 Learning Resources")

                # Show resources for first 5 missing skills
                for skill in missing_skills[:5]:
                    with st.expander(f"Learn {skill}"):
                        if skill in learning_resources:
                            resources = learning_resources[skill]

                            st.write("**Recommended Courses:**")
                            for course in resources['courses']:
                                st.write(
                                    f"• {course['course']} ({course['platform']})")

                            st.write("**Documentation:**")
                            st.write(
                                f"• [Official Documentation]({resources['documentation']})")

                            st.write("**Practice:**")
                            st.write(
                                f"• [Practice Platform]({resources['practice']})")
                        else:
                            st.write("**Recommended Learning Path:**")
                            st.write(
                                f"• Search for '{skill}' courses on Coursera, Udemy, or YouTube")
                            st.write(
                                f"• Practice on coding platforms like HackerRank or LeetCode")
                            st.write(f"• Build projects incorporating {skill}")

                # Action Plan
                st.subheader("🎯 Action Plan")
                st.markdown("""
                **Next Steps:**
                1. **Week 1-2**: Start with foundational skills from Phase 1
                2. **Month 1**: Complete at least 2 online courses for priority skills
                3. **Month 2-3**: Build projects incorporating learned skills
                4. **Month 4**: Focus on intermediate skills from Phase 2
                5. **Month 5-6**: Master advanced skills and update your resume
                6. **Ongoing**: Practice coding problems and contribute to open source projects
                """)
        else:
            st.error(
                "Could not extract text from the uploaded file. Please try a different file.")


if __name__ == "__main__":
    main()
