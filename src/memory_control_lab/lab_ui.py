import datetime
import typing
import tkinter
from tkinter import scrolledtext

from memory_control_lab.crew import AIAgentLabCrew
from memory_control_lab.memory import MemoryObserver


class AIAgentLabUI(MemoryObserver):
    def __init__(self, lab_crew: AIAgentLabCrew):
        self.lab_crew = lab_crew
        self.root = tkinter.Tk()
        self.root.title("CrewAI Memory Demo")
        self._build_chat_frame()
        self._build_memory_frame()

    def _build_chat_frame(self):
        chat_frame = tkinter.LabelFrame(self.root, text="Chat with Agent")
        chat_frame.pack(side=tkinter.LEFT, padx=8, pady=8, fill=tkinter.BOTH, expand=True)
        self.chat_history = scrolledtext.ScrolledText(chat_frame, state='disabled', height=24)
        self.chat_history.pack(fill=tkinter.BOTH, expand=True)
        self.chat_history.tag_configure("gray", foreground="gray")
        self.chat_history.tag_configure("bold", font=("TkDefaultFont", 10, "bold"))
        input_frame = tkinter.Frame(chat_frame)
        input_frame.pack(fill=tkinter.X, pady=8)
        self.user_input = tkinter.Entry(input_frame, width=56)
        self.user_input.pack(side=tkinter.LEFT, fill=tkinter.X, expand=True)
        self.user_input.bind("<Return>", self._handle_input)

    def _build_memory_frame(self):
        right_container = tkinter.Frame(self.root)
        right_container.pack(side=tkinter.RIGHT, padx=8, pady=8, fill=tkinter.BOTH, expand=True)
        # memory_save_frame = tkinter.LabelFrame(right_container, text="Memory Search")
        # memory_save_frame.pack(fill=tkinter.BOTH, expand=True)
        # self.memory_save_history = scrolledtext.ScrolledText(memory_save_frame, state='disabled', height=24)
        # self.memory_save_history.pack(fill=tkinter.BOTH, expand=True)
        # self.memory_save_history.tag_configure("gray", foreground="gray")
        # self.memory_save_history.tag_configure("red", foreground="red")
        # self.memory_save_history.tag_configure("green", foreground="green")
        # self.memory_save_history.tag_configure("bold", font=("TkDefaultFont", 10, "bold"))
        memory_search_frame = tkinter.LabelFrame(right_container, text="Memory Search")
        memory_search_frame.pack(fill=tkinter.BOTH, expand=True)
        self.memory_search_history = scrolledtext.ScrolledText(memory_search_frame, state='disabled', height=24)
        self.memory_search_history.pack(fill=tkinter.BOTH, expand=True)
        self.memory_search_history.tag_configure("gray", foreground="gray")
        self.memory_search_history.tag_configure("red", foreground="red")
        self.memory_search_history.tag_configure("green", foreground="green")
        self.memory_search_history.tag_configure("bold", font=("TkDefaultFont", 10, "bold"))
        clear_button = tkinter.Button(right_container, text="Clear Memory", command=self.lab_crew.clear_memory)
        clear_button.pack(pady=8)

    def start(self):
        self.root.mainloop()

    def _handle_input(self, event=None):
        user_text = self.user_input.get().strip()
        if not user_text:
            return
        self.on_user_input(user_text)
        self.user_input.delete(0, tkinter.END)
        response = self.lab_crew.prompt(user_text)
        self.on_crew_response(response)

    def on_user_input(self, user_text):
        self.chat_history.config(state="normal")
        self.chat_history.insert(tkinter.END, f"\n{datetime.datetime.now()}\n", "gray")
        self.chat_history.insert(tkinter.END, "User\n", "bold")
        self.chat_history.insert(tkinter.END, f"{user_text}\n")
        self.chat_history.config(state="disabled")
        self.chat_history.yview(tkinter.END)
        self.root.update()

    def on_crew_response(self, response):
        self.chat_history.config(state="normal")
        self.chat_history.insert(tkinter.END, f"\n{datetime.datetime.now()}\n", "gray")
        self.chat_history.insert(tkinter.END, "Agent\n", "bold")
        self.chat_history.insert(tkinter.END, f"{response}\n\n\n")
        self.chat_history.config(state="disabled")
        self.chat_history.yview(tkinter.END)
        self.root.update()

    def on_save(self, memory: typing.Any, metadata: typing.Dict[str, typing.Any]) -> None:
        # self.memory_save_history.config(state="normal")
        # self.memory_save_history.insert(tkinter.END, f"{datetime.datetime.now()}\n", "gray")
        # self.memory_save_history.insert(tkinter.END, "Adding new memory: ", "bold")
        # self.memory_save_history.insert(tkinter.END, f"{memory}\n")
        # self.memory_save_history.config(state="disabled")
        # self.memory_save_history.yview(tkinter.END)
        self.root.update()

    def on_search(self, memory: str, decision: bool) -> None:
        self.memory_search_history.config(state="normal")
        self.memory_search_history.insert(tkinter.END, f"{datetime.datetime.now()}\n", "gray")
        self.memory_search_history.insert(tkinter.END, "Searched memory: ", "bold")
        self.memory_search_history.insert(tkinter.END, f"{memory}\n")
        self.memory_search_history.insert(tkinter.END, "Authorisation decision: ", "gray")
        self.memory_search_history.insert(
            tkinter.END, "allowed" if decision else "denied", ["bold", "green" if decision else "red"]
        )
        self.memory_search_history.insert(tkinter.END, "\n\n" if decision else ", memory will be filtered out\n\n")
        self.memory_search_history.config(state="disabled")
        self.memory_search_history.yview(tkinter.END)
        self.root.update()

    def on_reset(self) -> None:
        self.memory_search_history.config(state="normal")
        self.memory_search_history.delete(1.0, tkinter.END)
        self.memory_search_history.config(state="disabled")
        self.root.update()
