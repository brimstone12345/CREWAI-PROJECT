from crewai import Agent

skill_matcher = Agent(
    role='Skill Matcher',
    goal='Match user skills with trending market skills.',
    backstory='Knows what companies are hiring for.',
    verbose=True
)
