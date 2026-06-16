import customtkinter as ctk
from view.interfaces.event_listener import EventListener
from view.themes.colors import ENTITY_COLORS

class MapCanvas(ctk.CTkCanvas, EventListener):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg=ENTITY_COLORS["empty"], **kwargs)

    def handle_event(self, event_name: str, payload: dict):
        if event_name == "TURN_COMPLETED":
            self._render_map(payload.get("matrix", []))

    def _render_map(self, matrix):
        self.delete("all")
        
        if not matrix:
            return

        rows = len(matrix)
        cols = len(matrix[0]) if rows > 0 else 0
        if cols == 0:
            return

        canvas_width = self.winfo_width()
        canvas_height = self.winfo_height()
        
        cell_size = min(canvas_width // cols, canvas_height // rows)
        if cell_size < 2: 
            cell_size = 2 

        for y, row in enumerate(matrix):
            for x, cell_type in enumerate(row):
                if cell_type and cell_type in ENTITY_COLORS:
                    color = ENTITY_COLORS[cell_type]
                    x0, y0 = x * cell_size, y * cell_size
                    x1, y1 = x0 + cell_size, y0 + cell_size
                    self.create_rectangle(x0, y0, x1, y1, fill=color, outline="")