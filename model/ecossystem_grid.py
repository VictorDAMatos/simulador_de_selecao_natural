"""
O ambiente compartilhado. Mantém o registro espacial de todas as entidades e as variáveis globais que modulam a simulação inteira.
Conteúdo principal
class EcosystemGrid
grid: list[list[list[Entity]]] # 2D, multi-entidade/célula
water_level: float
plant_repro_rate: float
add(entity), remove(entity)
get_neighbors(x, y, radius) → list[Entity]
entities_at(x, y) → list[Entity]
all_creatures() / all_plants()
Tasks vinculadas
T-03
"""
