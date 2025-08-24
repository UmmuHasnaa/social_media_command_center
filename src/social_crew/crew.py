from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class SocialCrew():
    """SocialCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def chief_marketing_officer(self) -> Agent:
        return Agent(
            config=self.agents_config['chief_marketing_officer'], # type: ignore[index]
            verbose=True
        )

    @agent
    def content_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['content_writer'], # type: ignore[index]
            verbose=True
        )

    @agent
    def graphic_designer(self) -> Agent:
        return Agent(
            config=self.agents_config['graphic_designer'], # type: ignore[index]
            verbose=True
        )

    @agent
    def video_editor(self) -> Agent:
        return Agent(
            config=self.agents_config['video_editor'], # type: ignore[index]
            verbose=True
        )

    @agent
    def community_engagement_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['community_engagement_manager'], # type: ignore[index]
            verbose=True
        )

    @agent
    def performance_analytics_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['performance_analytics_expert'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def chief_marketing_task(self) -> Task:
        return Task(
            config=self.tasks_config['chief_marketing_task'], # type: ignore[index]
        )

    @task
    def content_writer_task(self) -> Task:
        return Task(
            config=self.tasks_config['content_writer_task'], # type: ignore[index]
        )

    @task
    def graphic_designer_task(self) -> Task:
        return Task(
            config=self.tasks_config['graphic_designer_task'], # type: ignore[index]
        )

    @task
    def video_editor_task(self) -> Task:
        return Task(
            config=self.tasks_config['video_editor_task'], # type: ignore[index]
        )

    @task
    def community_engagement_task(self) -> Task:
        return Task(
            config=self.tasks_config['community_engagement_task'], # type: ignore[index]
        )

    @task
    def performance_analytics_task(self) -> Task:
        return Task(
            config=self.tasks_config['performance_analytics_task'], # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the SocialCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
