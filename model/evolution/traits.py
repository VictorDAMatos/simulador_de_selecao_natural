"""
Catálogo declarativo de todos os atributos especiais: vantagem mecânica, desvantagem embutida e pré-requisito matemático para desbloqueio.
Conteúdo principal
@dataclass Trait
name: str
prerequisite: Callable[[dict], bool]
apply_advantage(creature: Creature)
apply_disadvantage(creature: Creature)
TRAITS: dict[str, Trait]
Exemplos: TRAITS['Voador'] TRAITS['Venenoso']
Tasks vinculadas
T-10
"""
