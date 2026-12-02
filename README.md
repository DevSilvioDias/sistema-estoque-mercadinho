# 🛒 Sistema de Controle de Estoque - Mercadinho

Módulo inicial de lógica e manipulação de estruturas de dados em Python desenvolvido para automatizar o controle de mercadorias e a lista de compras de reposição semanal (Ceasa).

## 🚀 Funcionalidades Implementadas
- **Listagem de Cadastro:** Visualização rápida dos itens registrados no sistema.
- **Ordenação Alfabética:** Organização dinâmica do catálogo utilizando `sorted()` e funções `lambda`.
- **Alerta de Reposição (Relatório Ceasa):** Filtragem automática dos 3 itens com menor saldo em estoque para priorizar compras.
- **Busca Inteligente:** Pesquisa de produtos por nome parcial (*case-insensitive*) com exibição de preço unitário e saldo disponível.

## 🛠️ Tecnologias Utilizadas
- Python 3
- Estruturas de Dados (Tuplas), Slicing, Funções e Expressões Lambda

## 📈 Próximos Passos (Roadmap)
- [ ] Refatorar para Programação Orientada a Objetos (Classes `Produto` e `Estoque`)
- [ ] Implementar registro de vendas e baixa automática no saldo
- [ ] Persistência de dados em arquivo e banco de dados SQL