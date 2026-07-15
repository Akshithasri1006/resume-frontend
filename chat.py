import gradio as gr
import requests

# FastAPI Backend URL
API_URL = "https://resume-backend-fiaf.onrender.com"


def generate_resume_objective(name,job_role,skills,experience,education,career_goal,):
    try:
        payload = {
            "name": name,
            "job_role": job_role,
            "skills": [skill.strip() for skill in skills.split(",") if skill.strip()],
            "experience": int(experience),
            "education": education,
            "career_goal": career_goal,
        }

        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()
            return result["resume_objective"]
        else:
            return f"❌ Error: {response.text}"

    except Exception as e:
        return f"⚠️ {str(e)}"


with gr.Blocks(title="Resume Objective Generator") as demo:

    gr.Markdown(
        """
        # 📄 Resume Objective Generator
        Generate a professional and ATS-friendly resume objective in seconds.
        """
    )

    with gr.Row():
        with gr.Column():
            name = gr.Textbox(label="Name", placeholder="Enter your name")

            job_role = gr.Textbox(
                label="Desired Job Role",
                placeholder="Example: Python Developer",
            )

            skills = gr.Textbox(
                label="Skills (comma separated)",
                placeholder="Python, FastAPI, SQL, HTML, CSS",
            )

            experience = gr.Number(
                label="Years of Experience",
                value=0,
                precision=0,
            )

            education = gr.Textbox(
                label="Education",
                placeholder="B.Tech in Computer Science",
            )

            career_goal = gr.Textbox(
                label="Career Goal",
                lines=2,
                placeholder="Example: Build scalable web applications",
            )

            generate_btn = gr.Button("🚀 Generate Objective", variant="primary")

        with gr.Column():
            output = gr.Textbox(
                label="Generated Resume Objective",
                lines=8,
                interactive=False,
            )

    generate_btn.click(
        fn=generate_resume_objective,
        inputs=[
            name,
            job_role,
            skills,
            experience,
            education,
            career_goal,
        ],
        outputs=output,
    )


demo.launch()
