from crewai.memory.external.external_memory import ExternalMemory

from memory_control_lab.crew import AIAgentLabCrew
from memory_control_lab.lab_ui import AIAgentLabUI
from memory_control_lab.memory import SecureObservableMemoryStorage, ExternalMemoryStorage


if __name__ == '__main__':
    external_memory_storage = SecureObservableMemoryStorage(memory_storage=ExternalMemoryStorage())
    external_memory = ExternalMemory(storage=external_memory_storage)
    ui = AIAgentLabUI(lab_crew=AIAgentLabCrew(external_memory=external_memory))
    external_memory_storage.add_observer(ui)
    ui.start()
