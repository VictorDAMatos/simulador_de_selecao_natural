"""
Janela raiz do CustomTkinter. Monta o layout geral, instancia os componentes visuais e assina os eventos do bus para disparar re-renders.
Conteúdo principal
class MainWindow(ctk.CTk)
canvas: MapCanvas
panel: ManagementPanel
_on_turn_complete(data): chama canvas.render()
Botões Pausar/Retomar e Acelerar/Desacelerar
Botão Gerenciamento → abre ManagementPanel
Botão Estatísticas → abre StatsModal
Tasks vinculadas
T-17
"""
