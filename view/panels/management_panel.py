import customtkinter as ctk
from view.themes.fonts import FONT_TITLE, FONT_LABEL

class ManagementPanel(ctk.CTkFrame):
    def __init__(self, master, controller, **kwargs):
        super().__init__(master, **kwargs)
        self.controller = controller

        self.title_label = ctk.CTkLabel(self, text="Menu Divino", font=FONT_TITLE)
        self.title_label.pack(pady=15, padx=10)
        self.spawn_btn = ctk.CTkButton(self, text="Spawn Criatura", command=self._spawn_creature)
        self.spawn_btn.pack(pady=10, padx=10, fill="x")
        self.water_label = ctk.CTkLabel(self, text="Nível de Água", font=FONT_LABEL)
        self.water_label.pack(pady=(10, 0))
        self.water_slider = ctk.CTkSlider(self, from_=0, to=100, command=self._update_water)
        self.water_slider.pack(pady=5, padx=10, fill="x")
        self.plant_rate_label = ctk.CTkLabel(self, text="Taxa das Plantas", font=FONT_LABEL)
        self.plant_rate_label.pack(pady=(10, 0))
        self.plant_rate_slider = ctk.CTkSlider(self, from_=0, to=100, command=self._update_plant_rate)
        self.plant_rate_slider.pack(pady=5, padx=10, fill="x")
        self.size_label = ctk.CTkLabel(self, text="Tamanho do Mapa (Grid)", font=FONT_LABEL)
        self.size_label.pack(pady=(10, 0))
        self.size_slider = ctk.CTkSlider(self, from_=10, to=100, command=self._update_map_size)
        self.size_slider.pack(pady=5, padx=10, fill="x")

    def _spawn_creature(self):
        self.controller.spawn_manual_creature()

    def _update_water(self, value):
        self.controller.set_water_level(int(value))

    def _update_plant_rate(self, value):
        self.controller.set_plant_reproduction_rate(float(value))

    def _update_map_size(self, value):
        self.controller.set_map_size(int(value))