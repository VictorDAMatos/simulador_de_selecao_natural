"""
Responsável exclusivamente por renderizar o estado atual da grade a cada ciclo. Não guarda estado próprio sobre as entidades.
Conteúdo principal
class MapCanvas(ctk.CTkCanvas)
render(grid: EcosystemGrid)
_draw_entity(entity, cx, cy)
_draw_grid_lines()
cell_size = canvas_size / grid_size
Cores lidas de ENTITY_COLORS em settings.py
Tasks vinculadas
T-18
"""
