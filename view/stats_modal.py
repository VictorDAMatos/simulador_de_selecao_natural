"""
Janela modal de análise evolutiva. Lê o estado atual do grid e exibe a média e a moda de cada atributo, provando matematicamente a divergência de espécies.
Conteúdo principal
class StatsModal(ctk.CTkToplevel)
compute_stats(creatures) → dict[str, dict]
Usa statistics.mean() e statistics.mode()
Tabela: atributo | média | moda por linha
Auto-atualiza a cada N segundos
Tasks vinculadas
T-20
"""
