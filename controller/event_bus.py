"""
Barramento pub/sub que desacopla completamente o Model da View. O Model publica eventos; a View assina e reage sem jamais importar classes do Model.
Conteúdo principal
class EventBus # Singleton
subscribe(event: str, cb: Callable)
publish(event: str, payload: dict)
unsubscribe(event: str, cb: Callable)
Eventos: 'ENTITY_BORN' 'ENTITY_DIED'
'MUTATION' 'TURN_COMPLETE'
Tasks vinculadas
T-16
"""
