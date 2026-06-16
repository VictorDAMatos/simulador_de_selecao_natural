import customtkinter as ctk
from statistics import mode, mean, StatisticsError
from view.interfaces.event_listener import EventListener

class StatsModal(ctk.CTkToplevel, EventListener):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.title("Estatísticas da Simulação")
        self.geometry("300x250")
        
        self.population_label = ctk.CTkLabel(self, text="População Atual: 0")
        self.population_label.pack(pady=5)
        
        self.plants_label = ctk.CTkLabel(self, text="Quantidade de Plantas: 0")
        self.plants_label.pack(pady=5)

        self.mean_label = ctk.CTkLabel(self, text="Média Atributos: N/A")
        self.mean_label.pack(pady=5)

        self.mode_label = ctk.CTkLabel(self, text="Moda Atributos: N/A")
        self.mode_label.pack(pady=5)

    def handle_event(self, event_name: str, payload: dict):
        if event_name == "STATISTICS_UPDATED":
            self.population_label.configure(text=f"População Atual: {payload.get('population', 0)}")
            self.plants_label.configure(text=f"Quantidade de Plantas: {payload.get('plants', 0)}")
            self._update_attributes(payload.get('attributes_list', []))

    def _update_attributes(self, attributes):
        if not attributes:
            return
            
        avg = mean(attributes)
        self.mean_label.configure(text=f"Média Atributos: {avg:.2f}")

        try:
            moda_val = mode(attributes)
            self.mode_label.configure(text=f"Moda Atributos: {moda_val}")
        except StatisticsError:
            self.mode_label.configure(text="Moda Atributos: N/A")