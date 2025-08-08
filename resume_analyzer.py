from crewai import Agent

resume_analyzer = Agent(
    role='Resume Analyzer',
    goal='Extract skills and experience from resumes.',
    backstory='Expert at reading and understanding resumes.',
    verbose=True
)
