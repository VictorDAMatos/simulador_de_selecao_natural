"""
Gerencia o ciclo de turnos. Itera sobre um snapshot das entidades para que mortes mid-turn não corrompam a iteração em curso.
Conteúdo principal
class SimulationLoop
step(): processa um turno completo
snapshot = list(grid.all_entities()) # cópia antes de iterar
Remove mortos somente após iterar todos
Publica TURN_COMPLETE no EventBus ao final
Referência ao TimeControl e ao EventBus
Tasks vinculadas
T-13 T-14
"""
