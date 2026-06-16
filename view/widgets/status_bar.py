import customtkinter as ctk
from view.interfaces.event_listener import EventListener
from view.themes.fonts import FONT_DIGITAL

class StatusBar(ctk.CTkFrame, EventListener):
    def __init__(self, master, **kwargs):
        super().__init__(master, height=30, corner_radius=0, **kwargs)
        
        self.status_label = ctk.CTkLabel(
            self, 
            text="Estado: Aguardando Inicialização", 
            font=FONT_DIGITAL,
            anchor="w"
        )
        self.status_label.pack(side="left", padx=15, fill="x", expand=True)
        
        self.turn_label = ctk.CTkLabel(
            self, 
            text="Turno: 0", 
            font=FONT_DIGITAL,
            anchor="e"
        )
        self.turn_label.pack(side="right", padx=15)

    def handle_event(self, event_name: str, payload: dict):
        if event_name == "TURN_COMPLETED":
            current_turn = payload.get("turn", 0)
            self.turn_label.configure(text=f"Turno: {current_turn}")
        elif event_name == "SIMULATION_PAUSED":
            self.status_label.configure(text="Estado: PAUSADO", text_color="#EF4444")
        elif event_name == "SIMULATION_RESUMED":
            self.status_label.configure(text="Estado: EM EXECUÇÃO", text_color="#22C55E")