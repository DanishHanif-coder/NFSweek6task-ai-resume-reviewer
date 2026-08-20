import streamlit as st
import google.generativeai as genai
import json

# Page Setup
st.set_page_config(page_title="AI Resume Reviewer", page_icon="📄", layout="centered")

st.title("📄 AI Resume Reviewer & Career Advisor")
st.write("Upload your resume text to get structured AI feedback, score, and improvements!")

# Sidebar for API Key
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

# Input Fields
job_role = st.text_input("Target Job Role (e.g., Python Developer, Data Analyst)", "Software Engineer")
resume_text = st.text_area("Paste your Resume Text here:", height=200)

submit_btn = st.button("Analyze Resume")

if submit_btn:
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar!")
    elif not resume_text.strip():
        st.warning("Please paste your resume text!")
    else:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-3.6-flash")

            # Structured Prompt Design
            prompt = f"""
            You are an expert HR Manager and Technical Recruiter.
            Analyze the following resume for the target role: "{job_role}".

            Resume Content:
            "{resume_text}"

            Return your response STRICTLY as a valid JSON object with the following keys:
            - "match_score": (integer out of 100)
            - "strengths": (list of 3 string bullet points)
            - "weaknesses": (list of 3 string bullet points)
            - "actionable_improvements": (list of 3 string recommendations)

            Do not include any extra text or markdown outside the JSON block.
            """

            with st.spinner("Analyzing resume with Gemini AI..."):
                response = model.generate_content(prompt)
                
                # Cleaning response for JSON parsing
                response_text = response.text.replace("```json", "").replace("```", "").strip()
                data = json.loads(response_text)

            # Displaying Structured Output
            st.success("Analysis Complete!")
            
            st.metric(label="Overall Match Score", value=f"{data['match_score']}/100")
            
            st.subheader("✅ Key Strengths")
            for item in data['strengths']:
                st.write(f"- {item}")

            st.subheader("⚠️ Areas for Improvement")
            for item in data['weaknesses']:
                st.write(f"- {item}")

            st.subheader("💡 Actionable Recommendations")
            for item in data['actionable_improvements']:
                st.write(f"- {item}")

        except Exception as e:
            st.error(f"Error processing request: {e}")