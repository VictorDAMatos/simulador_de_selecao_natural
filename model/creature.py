"""
A classe central da simulação. Comportamento emergente: não há subclasses de presa ou predador — tudo é determinado pelo fenótipo e pelo contexto do turno.
Conteúdo principal
class Creature(Entity)
energy, speed, weight, size, perception_range: float
traits: list[Trait]
decide(grid) → Action # avalia vizinhança e escolhe ação
move(dx, dy)
hunt(target: Entity)
eat(plant: Plant)
metabolize() # energy -= custo_exponencial(size, speed)
reproduce(partner, grid) → Creature | None
Tasks vinculadas
T-05 T-06 T-07 T-08
"""
