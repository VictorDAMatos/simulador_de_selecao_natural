import random
import customtkinter as ctk
from view.windows.main_window import MainWindow

class MockController:
    def spawn_manual_creature(self):
        print("[Mock Controller] Executado: Spawn manual de uma nova criatura.")

    def set_water_level(self, value):
        print(f"[Mock Controller] Alterado: Nível de água definido para {value}.")

    def set_plant_reproduction_rate(self, value):
        print(f"[Mock Controller] Alterado: Taxa das plantas definida para {value}.")

    def set_map_size(self, value):
        print(f"[Mock Controller] Alterado: Redimensionar matriz para {value}x{value}.")

    def pause_simulation(self):
        print("[Mock Controller] Comando: Pausar Simulação.")
        global event_bus
        event_bus.publish("SIMULATION_PAUSED", {})

    def resume_simulation(self):
        print("[Mock Controller] Comando: Retomar Simulação.")
        global event_bus
        event_bus.publish("SIMULATION_RESUMED", {})

    def increase_speed(self):
        print("[Mock Controller] Comando: Aumentar velocidade (>>).")

    def decrease_speed(self):
        print("[Mock Controller] Comando: Diminuir velocidade (<<).")

class MockEventBus:
    def __init__(self):
        self._listeners = []

    def subscribe(self, listener):
        if listener not in self._listeners:
            self._listeners.append(listener)

    def publish(self, event_name, payload):
        for listener in self._listeners:
            listener.handle_event(event_name, payload)

if __name__ == "__main__":
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")
    event_bus = MockEventBus()
    controller = MockController()
    app = MainWindow(controller=controller, event_bus=event_bus)
    def alimentar_interface_com_dados():
        print("[Mock Sistema] A enviar dados do Turno 1 para a View...")
        opcoes = ["", "", "", "", "plant", "prey", "predator"]
        matriz_ficticia = [[random.choice(opcoes) for _ in range(30)] for _ in range(30)]
        event_bus.publish("TURN_COMPLETED", {
            "turn": 1,
            "matrix": matriz_ficticia
        })
        event_bus.publish("STATISTICS_UPDATED", {
            "population": 24,
            "plants": 45,
            "attributes_list": [random.randint(10, 25) for _ in range(15)]
        })
    app.after(1000, alimentar_interface_com_dados)
    app.mainloop()