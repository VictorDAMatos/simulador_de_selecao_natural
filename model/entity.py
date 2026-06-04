"""
Classe abstrata que define identidade e ciclo de vida de qualquer objeto do mapa. Toda entidade do sistema herda daqui.
Conteúdo principal
class Entity(ABC)
id: UUID # gerado automaticamente no __init__
x: int, y: int
alive: bool = True
@abstractmethod update(grid: EcosystemGrid)
__eq__ e __hash__ baseados no id
Tasks vinculadas
T-02
"""
