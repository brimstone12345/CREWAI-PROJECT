from crewai import Crew
from agents.resume_analyzer import resume_analyzer
from agents.skill_matcher import skill_matcher
from agents.job_market_scanner import job_market_scanner
from agents.career_recommender import career_recommender

crew = Crew(
    agents=[
        resume_analyzer,
        skill_matcher,
        job_market_scanner,
        career_recommender
    ],
    verbose=True
)

result = crew.kickoff("Analyze my resume and suggest the best career options.")
print(result)
