import customtkinter as ctk
from view.widgets.map_canvas import MapCanvas
from view.panels.management_panel import ManagementPanel
from view.widgets.control_bar import ControlBar
from view.widgets.status_bar import StatusBar
from view.windows.stats_modal import StatsModal
from view.interfaces.event_listener import EventListener

class MainWindow(ctk.CTk, EventListener):
    def __init__(self, controller, event_bus):
        super().__init__()
        self.title("Simulador de Seleção Natural")
        self.geometry("1150x800")
        
        self.controller = controller
        self.event_bus = event_bus
        self.stats_modal = None
        
        self._build_ui()
        self._subscribe_to_events()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=0)
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.canvas = MapCanvas(self)
        self.canvas.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.management_panel = ManagementPanel(self, self.controller)
        self._panel_visible = False
        self.control_bar = ControlBar(self, self.controller)
        self.control_bar.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=(0, 5))
        self.manage_btn = ctk.CTkButton(
            self.control_bar, 
            text="Gerenciar Simulação ⚙️", 
            command=self._toggle_management_panel,
            fg_color="#4B5563",
            hover_color="#374151"
        )
        self.manage_btn.grid(row=0, column=4, padx=5, pady=10, sticky="ew")
        self.control_bar.grid_columnconfigure(4, weight=1)
        self.stats_btn = ctk.CTkButton(
            self.control_bar, 
            text="Estatísticas 📊", 
            command=self._open_stats
        )
        self.stats_btn.grid(row=0, column=5, padx=5, pady=10, sticky="ew")
        self.control_bar.grid_columnconfigure(5, weight=1)
        self.status_bar = StatusBar(self)
        self.status_bar.grid(row=2, column=0, columnspan=2, sticky="ew")

    def _toggle_management_panel(self):
        if self._panel_visible:
            self.management_panel.grid_forget()
            self._panel_visible = False
        else:
            self.management_panel.grid(row=0, column=1, sticky="ns", padx=(0, 10), pady=10)
            self._panel_visible = True

    def _open_stats(self):
        if self.stats_modal is None or not self.stats_modal.winfo_exists():
            self.stats_modal = StatsModal(self)
            self.event_bus.subscribe(self.stats_modal)
        else:
            self.stats_modal.focus()

    def _subscribe_to_events(self):
        self.event_bus.subscribe(self.canvas)
        self.event_bus.subscribe(self.status_bar)
        self.event_bus.subscribe(self)

    def handle_event(self, event_name: str, payload: dict):
        if event_name == "SIMULATION_PAUSED":
            self.title("Simulador de Seleção Natural - [PAUSADO]")
        elif event_name == "SIMULATION_RESUMED":
            self.title("Simulador de Seleção Natural")