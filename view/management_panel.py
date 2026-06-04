"""
Painel de intervenção ("Ferramentas Divinas"): spawn manual de criaturas e ajuste das variáveis do ecossistema em tempo real via sliders.
Conteúdo principal
class ManagementPanel(ctk.CTkFrame)
_spawn_form(): campos energy, speed, weight, size, perception
_on_spawn(): instancia Creature e insere no grid
Slider água → grid.water_level (via controller)
Slider taxa plantas → grid.plant_repro_rate
Tasks vinculadas
T-19
"""
