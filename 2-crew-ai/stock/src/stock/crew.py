from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import SerperDevTool
from stock.tools.serper_safe_tool import SerperSafeTool
from typing import List
from pydantic import BaseModel, Field

class TrandingCompany(BaseModel):
    """ A company that is currently trending in the news and financial developments """
    name: str=Field(..., description="The name of the company")
    ticker: str=Field(..., description="The ticker symbol of the company")
    reason: str=Field(..., description="The reason why the company is trending")

class TrandingCompanyList(BaseModel):
    """ A list of companies that are currently trending in the news and financial developments """
    companies: List[TrandingCompany]=Field(..., description="The list of companies that are currently trending in the news and financial developments")

class TrandingCompanyResearch(BaseModel):
    """ A research on a company that is currently trending in the news and financial developments """
    name: str=Field(..., description="The name of the company")
    market_position: str=Field(..., description="The market position of the company")
    future_outlook: str=Field(..., description="The future outlook of the company")
    investment_potential: str=Field(..., description="The investment potential of the company")

class TrandingCompanyResearchList(BaseModel):
    """ A list of research on companies that are currently trending in the news and financial developments """
    research: List[TrandingCompanyResearch]=Field(..., description="The list of research on companies that are currently trending in the news and financial developments")

@CrewBase
class Stock():
    """Stock crew"""

    agents: List[BaseAgent]
    tasks: List[Task]
    agents_config='config/agents.yaml'
    tasks_config='config/tasks.yaml'

    @agent
    def tranding_company_finder(self) -> Agent:
        return Agent(
            config=self.agents_config['tranding_company_finder'],
            verbose=True,
            tools=[SerperSafeTool()]
        )

    @agent
    def financial_researcher(self) -> Agent:
     return Agent(
        config=self.agents_config['financial_researcher'],
        verbose=True,
        tools=[SerperSafeTool()]
     )

    @agent
    def stock_picker(self) -> Agent:
        return Agent(
            config=self.agents_config['stock_picker'],
            verbose=True
        )

    @agent
    def stock_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['stock_manager'],
            verbose=True
        )

    @task
    def find_tranding_company_task(self) -> Task:
        return Task(
            config=self.tasks_config['find_tranding_company_task'],
            expected_output="A list of trending companies with name, ticker, and reason"
        )

    @task
    def financial_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['financial_research_task'],
            expected_output="A list of company research entries: name, market_position, future_outlook, investment_potential"
        )

    @task
    def pick_best_company_task(self) -> Task:
        return Task(
            config=self.tasks_config['pick_best_company_task']
        )

    @crew
    def crew(self) -> Crew:
        manager= Agent(
            config=self.agents_config['stock_manager'],
            allow_delegation=True
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            verbose=True,
            manager_agent=manager
        )