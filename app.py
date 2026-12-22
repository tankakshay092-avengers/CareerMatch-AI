
import streamlit as st
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, KeepTogether
)

from utils.resume_parser import extract_resume_text
from utils.skills_extractor import extract_skills
from utils.job_analyzer import analyze_job_description, calculate_match
from utils.skill_recommender import recommend_skills
from utils.resume_improver import generate_resume_suggestions


# ==========================================
# PDF REPORT GENERATOR
# ==========================================

def create_pdf_report(result, resume_skills, recommendations,
                      improvement_suggestions):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=20,
        spaceAfter=10
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#2457A7"),
        spaceBefore=15,
        spaceAfter=8,
        keepWithNext=True
    )

    body_style = styles["BodyText"]
    story = []

    story.append(Paragraph("CareerMatch AI", title_style))

    story.append(
        Paragraph(
            "Resume & Job Matching Analysis Report",
            ParagraphStyle(
                "Subtitle",
                parent=body_style,
                alignment=TA_CENTER
            )
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Report Generated: " +
            datetime.now().strftime("%d %B %Y, %I:%M %p"),
            body_style
        )
    )

    story.append(Spacer(1, 15))

    # MATCH SUMMARY
    story.append(
        Paragraph("1. Job Compatibility Overview", heading_style)
    )

    summary_data = [
        ["Match Score", "Required Skills", "Matched Skills", "Missing Skills"],
        [
            f"{result['score']}%",
            str(len(result["required"])),
            str(len(result["matched"])),
            str(len(result["missing"]))
        ]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[125, 125, 125, 125]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2457A7")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(summary_table)

    # MATCHED SKILLS
    story.append(Paragraph("2. Matched Skills", heading_style))

    if result["matched"]:
        for skill in result["matched"]:
            story.append(
                Paragraph("- " + escape(str(skill)), body_style)
            )
    else:
        story.append(Paragraph("No matched skills found.", body_style))

    # MISSING SKILLS
    story.append(Paragraph("3. Missing Skills", heading_style))

    if result["missing"]:
        for skill in result["missing"]:
            story.append(
                Paragraph("- " + escape(str(skill)), body_style)
            )
    else:
        story.append(Paragraph("No missing skills detected.", body_style))

    # RESUME SKILLS
    story.append(
        Paragraph("4. Skills Found in Resume", heading_style)
    )

    story.append(
        Paragraph(
            escape(", ".join(resume_skills))
            if resume_skills else "No supported skills detected.",
            body_style
        )
    )

    # RECOMMENDATIONS
    story.append(
        Paragraph("5. Smart Skill Recommendations", heading_style)
    )

    if recommendations:
        for item in recommendations:
            story.append(
                KeepTogether([
                    Paragraph(
                        "<b>" + escape(str(item["skill"])) + "</b>",
                        body_style
                    ),
                    Paragraph(
                        escape(str(item["recommendation"])),
                        body_style
                    ),
                    Spacer(1, 8)
                ])
            )
    else:
        story.append(
            Paragraph("No additional recommendations.", body_style)
        )

    # IMPROVEMENT SUGGESTIONS
    if improvement_suggestions:

        for index, item in enumerate(improvement_suggestions):

            suggestion_block = []

            if index == 0:
                suggestion_block.append(
                    Paragraph(
                        "6. Resume Improvement Suggestions",
                        heading_style
                    )
                )

            suggestion_block.extend([
                Paragraph(
                    "<b>" + escape(str(item["category"])) +
                    " | Priority: " + escape(str(item["priority"])) +
                    "</b>",
                    body_style
                ),
                Paragraph(
                    escape(str(item["suggestion"])),
                    body_style
                ),
                Spacer(1, 8)
            ])

            story.append(KeepTogether(suggestion_block))

    else:
        story.append(
            Paragraph(
                "6. Resume Improvement Suggestions",
                heading_style
            )
        )
        story.append(
            Paragraph("No suggestions available.", body_style)
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "CareerMatch AI | Automated Resume Analysis Report",
            ParagraphStyle(
                "Footer",
                parent=body_style,
                alignment=TA_CENTER,
                textColor=colors.grey
            )
        )
    )

    document.build(story)
    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# STREAMLIT CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CareerMatch AI",
    page_icon="🎯",
    layout="wide"
)


# ==========================================
# CUSTOM PROFESSIONAL DESIGN
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #10131c;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    padding: 28px;
    border-radius: 16px;
    background: linear-gradient(120deg, #172554, #312e81);
    border: 1px solid #3b4b80;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.section-card {
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(150, 160, 190, 0.25);
    background: rgba(100, 116, 139, 0.07);
    margin-bottom: 15px;
}

.small-label {
    color: #aab4ca;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: rgba(100, 116, 139, 0.10);
    border: 1px solid rgba(150, 160, 190, 0.25);
    padding: 16px;
    border-radius: 12px;
}

div[data-testid="stMetricValue"] {
    font-size: 28px;
    font-weight: 700;
}

.stButton button, .stDownloadButton button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

.footer {
    text-align: center;
    color: #9ca3af;
    padding-top: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🎯 CareerMatch AI</h1>
    <p>Smart Resume Analysis & Job Compatibility Platform</p>
    <p>Upload your resume, analyse job requirements and discover
    opportunities to improve your professional profile.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "resume_skills" not in st.session_state:
    st.session_state.resume_skills = []

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None


# ==========================================
# RESUME UPLOAD
# ==========================================

st.header("📄 Candidate Profile")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    file_changed = (
        st.session_state.uploaded_file_name != uploaded_file.name
    )

    if file_changed or not st.session_state.resume_text:

        try:
            uploaded_file.seek(0)

            resume_text = extract_resume_text(uploaded_file)

            if resume_text:

                st.session_state.resume_text = resume_text
                st.session_state.resume_skills = extract_skills(resume_text)
                st.session_state.analysis = None
                st.session_state.uploaded_file_name = uploaded_file.name

                st.success("Resume uploaded successfully!")

            else:
                st.warning("No readable text found in this PDF.")

        except Exception as e:
            st.error(f"Resume processing error: {e}")


if st.session_state.resume_text:

    with st.expander("📃 View Uploaded Resume Text"):
        st.write(st.session_state.resume_text)

    st.subheader("🧠 Candidate Skills")

    if st.session_state.resume_skills:
        st.write(", ".join(st.session_state.resume_skills))
    else:
        st.info("No supported skills detected.")


# ==========================================
# JOB DESCRIPTION
# ==========================================

st.divider()

st.header("💼 Job Description Analysis")

job_description = st.text_area(
    "Paste the Job Description:",
    height=160,
    placeholder="Enter job requirements and skills..."
)

if st.button("🚀 Analyze My Resume", type="primary",
             use_container_width=True):

    if not st.session_state.resume_text:
        st.warning("Please upload your resume first.")

    elif not job_description.strip():
        st.warning("Please enter a Job Description.")

    else:

        required_skills = analyze_job_description(job_description)

        if not required_skills:
            st.warning(
                "No supported skills detected in the job description."
            )

        else:

            score, matched_skills, missing_skills = calculate_match(
                st.session_state.resume_skills,
                required_skills
            )

            st.session_state.analysis = {
                "score": score,
                "required": required_skills,
                "matched": matched_skills,
                "missing": missing_skills
            }


# ==========================================
# PROFESSIONAL DASHBOARD
# ==========================================

if st.session_state.analysis:

    result = st.session_state.analysis

    st.divider()

    st.header("📊 Professional Candidate Dashboard")

    st.caption("Your resume analysis at a glance.")

    # TOP METRICS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "🎯 Match Score",
        f"{result['score']}%"
    )

    col2.metric(
        "📋 Required Skills",
        len(result["required"])
    )

    col3.metric(
        "✅ Matched Skills",
        len(result["matched"])
    )

    col4.metric(
        "📚 Missing Skills",
        len(result["missing"])
    )

    st.progress(
        max(0.0, min(1.0, result["score"] / 100))
    )

    if result["score"] >= 75:
        st.success("Strong skill alignment with this job description.")

    elif result["score"] >= 50:
        st.info("Moderate skill alignment. Some improvements may help.")

    else:
        st.warning("More job-relevant skills may be needed.")

    # PROFILE SUMMARY
    st.subheader("👤 Candidate Profile Summary")

    summary_col1, summary_col2 = st.columns(2)

    with summary_col1:
        st.markdown(
            f"""
            <div class="section-card">
                <div class="small-label">Resume Skills Detected</div>
                <h2>{len(st.session_state.resume_skills)}</h2>
                <p>Supported skills found in your resume.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with summary_col2:
        st.markdown(
            f"""
            <div class="section-card">
                <div class="small-label">Job Requirements Matched</div>
                <h2>{len(result['matched'])} / {len(result['required'])}</h2>
                <p>Detected requirements matching your resume.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # SKILL ANALYSIS TABS
    st.divider()

    st.subheader("🔍 Skills Analysis")

    matched_tab, missing_tab, all_tab = st.tabs([
        "✅ Matched Skills",
        "📚 Missing Skills",
        "📋 All Required Skills"
    ])

    with matched_tab:

        if result["matched"]:
            for skill in result["matched"]:
                st.success(f"✓ {skill}")
        else:
            st.info("No matched skills found.")

    with missing_tab:

        if result["missing"]:
            for skill in result["missing"]:
                st.warning(f"○ {skill}")
        else:
            st.success("No missing skills detected.")

    with all_tab:

        for skill in result["required"]:
            if skill in result["matched"]:
                st.write(f"✅ {skill}")
            else:
                st.write(f"⚠️ {skill}")

    # SMART RECOMMENDATIONS
    st.divider()

    st.header("💡 Smart Skill Recommendations")

    recommendations = []

    if result["missing"]:

        recommendations = recommend_skills(result["missing"])

        for item in recommendations:

            with st.expander(f"📘 Learn {item['skill']}"):

                st.write(item["recommendation"])

    else:
        st.success(
            "Your detected skills cover all detected job requirements."
        )

    # ADVANCED RESUME IMPROVEMENT
    st.divider()

    st.header("📝 Resume Improvement Suggestions")

    improvement_suggestions = generate_resume_suggestions(
        st.session_state.resume_text,
        st.session_state.resume_skills,
        result["missing"]
    )

    for item in improvement_suggestions:

        with st.expander(f"💡 {item['category']}"):

            priority = item["priority"]

            if priority == "High":
                st.error("🔴 Priority: High")

            elif priority == "Medium":
                st.warning("🟡 Priority: Medium")

            else:
                st.info("🔵 Priority: Low")

            st.write(item["suggestion"])

    # PDF DOWNLOAD
    st.divider()

    st.header("📥 Download Your Analysis Report")

    try:

        pdf_data = create_pdf_report(
            result,
            st.session_state.resume_skills,
            recommendations,
            improvement_suggestions
        )

        st.download_button(
            label="📄 Download PDF Analysis Report",
            data=pdf_data,
            file_name="CareerMatch_AI_Analysis_Report.pdf",
            mime="application/pdf",
            type="primary",
            use_container_width=True
        )

    except Exception as e:
        st.error(f"PDF report generation error: {e}")

    # COMPLETE REPORT
    with st.expander("📋 View Complete Analysis Report"):

        st.write("Required Skills:", result["required"])
        st.write("Matched Skills:", result["matched"])
        st.write("Missing Skills:", result["missing"])
        st.write("Match Score:", f"{result['score']}%")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    CareerMatch AI | Smart Resume & Job Compatibility Platform
    <br>
    Built with Python, Streamlit and Machine Learning Tools
</div>
""", unsafe_allow_html=True)
