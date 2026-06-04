"""
Entidade estática que cresce passivamente e serve como base alimentar do ecossistema. Não possui lógica de decisão própria.
Conteúdo principal
class Plant(Entity)
energy_value: float
update(grid): sorteia reprodução a cada turno
get_eaten(amount) → float: reduz energia; marca dead se zerou
spawn_nearby(grid): insere nova Plant em célula adjacente
Tasks vinculadas
T-04
"""
