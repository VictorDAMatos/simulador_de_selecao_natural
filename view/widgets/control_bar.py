import customtkinter as ctk

class ControlBar(ctk.CTkFrame):
    def __init__(self, master, controller, **kwargs):
        super().__init__(master, **kwargs)
        self.controller = controller
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)

        self.pause_btn = ctk.CTkButton(
            self, 
            text="Pausar", 
            command=self._pause,
            fg_color="#8B0000",
            hover_color="#A52A2A"
        )
        self.pause_btn.grid(row=0, column=0, padx=5, pady=10, sticky="ew")

        self.resume_btn = ctk.CTkButton(
            self, 
            text="Retomar", 
            command=self._resume,
            fg_color="#006400",
            hover_color="#228B22"
        )
        self.resume_btn.grid(row=0, column=1, padx=5, pady=10, sticky="ew")

        self.slower_btn = ctk.CTkButton(
            self, 
            text="Desacelerar (<<)", 
            command=self._decrease_speed
        )
        self.slower_btn.grid(row=0, column=2, padx=5, pady=10, sticky="ew")

        self.faster_btn = ctk.CTkButton(
            self, 
            text="Acelerar (>>)", 
            command=self._increase_speed
        )
        self.faster_btn.grid(row=0, column=3, padx=5, pady=10, sticky="ew")

    def _pause(self):
        self.controller.pause_simulation()

    def _resume(self):
        self.controller.resume_simulation()

    def _decrease_speed(self):
        self.controller.decrease_speed()

    def _increase_speed(self):
        self.controller.increase_speed()