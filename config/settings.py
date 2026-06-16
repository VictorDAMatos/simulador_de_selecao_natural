"""
Única fonte de verdade para todas as constantes configuráveis. Nenhuma camada deve hardcodar valores numéricos — tudo vem daqui, facilitando ajustes e balanceamento.
Conteúdo principal
GRID_WIDTH, GRID_HEIGHT: int
INITIAL_WATER_LEVEL: float
BASE_PLANT_REPRO_RATE: float
METABOLISM_EXPONENT: float # custo = base ** size
MUTATION_RATE, MUTATION_MAGNITUDE: float
TRAIT_PREREQUISITES: dict[str, dict]
ENTITY_COLORS: dict[str, str] # para o canvas
Tasks vinculadas
T-01
"""
