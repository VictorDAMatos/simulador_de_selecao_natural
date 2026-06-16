"""
Aplica variações nos atributos durante a reprodução (distribuição normal centrada no atributo do pai) e decide via pré-requisitos se um trait especial é desbloqueado.
Conteúdo principal
mutate_attributes(attrs: dict) → dict
check_trait_unlock(attrs: dict) → list[str]
MUTATION_RATE e MAGNITUDE importados de settings
Variação: attr_filho = attr_pai + Normal(0, MAGNITUDE)
Tasks vinculadas
T-09 T-11
"""
