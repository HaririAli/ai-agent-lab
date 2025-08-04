import crewai
from crewai.memory.external.external_memory import ExternalMemory


class AIAgentLabCrew:
    EXPECTED_OUTPUT = "ALWAYS outline what information you remember about the user."

    def __init__(self, external_memory: ExternalMemory):
        self.external_memory = external_memory
        self.agent = crewai.Agent(
            role="Personal Assistant",
            goal="Assist the user with tasks or Q&A.",
            backstory="A personal assistant with a sharp memory.",
            verbose=False,
            llm_model="openrouter/mistralai/mistral-7b-instruct"
        )
        self.crew = crewai.Crew(
            agents=[self.agent],
            verbose=False,
            metrics=False,
            external_memory=self.external_memory
        )

    def prompt(self, user_input):
        self.crew.tasks = [crewai.Task(description=user_input, agent=self.agent, expected_output=self.EXPECTED_OUTPUT)]
        response = self.crew.kickoff()
        return response

    def clear_memory(self):
        self.external_memory.reset()
