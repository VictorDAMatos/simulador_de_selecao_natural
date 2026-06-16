"""
Controla o agendamento dos turnos em thread separada, sem bloquear a thread da UI do CustomTkinter.
Conteúdo principal
class TimeControl
_thread: threading.Thread
_pause_event: threading.Event
interval: float # segundos entre turnos
pause() / resume()
set_speed(factor: float)
_run_loop(): chama loop.step() em intervalo configurável
Tasks vinculadas
T-15
"""
