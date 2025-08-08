from crewai import Agent

job_market_scanner = Agent(
    role='Job Market Scanner',
    goal='Scan job portals and find high-demand roles.',
    backstory='Expert at monitoring job trends.',
    verbose=True
)
