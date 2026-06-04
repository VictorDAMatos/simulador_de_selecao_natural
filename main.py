"""
Ponto de entrada da aplicação. Instancia e conecta as três camadas MVC, injeta o EventBus e chama o mainloop do CustomTkinter. É o único arquivo onde Model, Controller e View se conhecem mutuamente.
Conteúdo principal
main()
Cria EcosystemGrid, SimulationLoop e MainWindow
Assina callbacks do EventBus entre Controller e View
Regra: nenhuma outra camada importa as outras duas
Tasks vinculadas
T-01
"""
