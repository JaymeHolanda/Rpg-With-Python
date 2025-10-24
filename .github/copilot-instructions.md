### Contexto rápido

Repositório pequeno em Python com classes de personagem para um RPG. Atualmente há apenas `Classes.py` (contém um stub da classe `Personagem`) e um arquivo `txt.txt` vazio. Não há testes, build tools ou dependências externas declaradas.

### Objetivo do agente

1. Ser produtivo rapidamente: proponha implementações coerentes para as classes de personagem e pequenas melhorias incrementais (ex.: inicializadores, métodos de ataque/defesa, representação `__str__`).
2. Manter alterações pequenas e seguras: cada PR deve adicionar/alterar o mínimo necessário, com código legível e docstrings em português.
3. Priorizar clareza sobre otimizações: o projeto é didático — prefira código explícito e simples.

### Convenções do projeto (detectadas)

- Código Python no diretório raiz. Arquivos atuais: `Classes.py`, `txt.txt`.
- Comentários e texto em português. Use português para mensagens, docstrings e commits.
- Estrutura de classe: `Personagem` será a ficha base — crie atributos comuns (nome, vida, ataque, defesa, nível) e métodos típicos (`recebe_dano`, `atacar`, `curar`, `__str__`).

### Regras para o agente ao editar o repositório

- Faça mudanças pequenas e facilmente revisáveis (1–3 arquivos por PR).
- Inclua docstrings em português para classes e métodos novos.
- Não adicione dependências externas sem pedir permissão.
- Se criar um novo arquivo utilitário, adicione um comentário curto explicando o propósito e exemplos de uso.

### Padrões de implementação recomendados (exemplos aplicáveis)

- Inicializador de `Personagem`:
  - parâmetros: `nome: str`, `vida: int = 100`, `ataque: int = 10`, `defesa: int = 5`, `nivel: int = 1`.
  - valide tipos básicos e valores não-negativos.

- Métodos úteis:
  - `atacar(self, outro: 'Personagem') -> int`: calcula dano bruto = max(0, self.ataque - outro.defesa) e aplica `recebe_dano` no alvo; retorna dano causado.
  - `recebe_dano(self, valor: int) -> None`: reduz `vida` até mínimo 0.
  - `curar(self, valor: int) -> None`: aumenta `vida` — não supere um limite opcional `vida_max` se criado.
  - `__str__`: resumo curto com nome, vida e nível.

### Fluxos de trabalho e comandos (assumidos)

- Execução: use `python Classes.py` para rodar scripts ad-hoc. Se criar um runner (ex.: `main.py`), documente como executá-lo no README.
- Testes: não há framework de testes presente. Se adicionar testes, prefira `pytest` e documente como instalar (`pip install pytest`) e rodar (`pytest`).

### Integrações e limites conhecidos

- Não há integrações externas detectáveis (APIs, banco de dados, etc.).
- Não altere globalmente a estrutura do projeto (mover arquivos entre pastas) sem indicar no PR porque o repositório é pequeno e convenções de caminho são simples.

### Exemplos de PRs aceitáveis

- Implementar `Personagem` completo em `Classes.py` com métodos básicos e docstrings.
- Adicionar `main.py` com um pequeno exemplo de combate entre dois personagens e instruções de execução no README.

### O que pedir ao humano quando necessário

- Preferências de design (ex.: existência de `vida_max`, regras de crítico/elementos).
- Se deseja suporte a persistência, testes automáticos ou CI — essas mudanças aumentam o escopo.

### Notas finais

- Trabalhe em branchs curtas e descreva mudanças no commit em português.
- Mantenha PRs focadas e com exemplos de execução quando alterar comportamento público.
