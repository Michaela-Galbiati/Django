"""Original synthetic samples, not data from the previous database."""
from datetime import date

POSTS = (
    {"pk": 1, "title": "Arquitetura que começa simples", "category": "Engenharia", "resumo": "Como organizar responsabilidades em uma aplicação sem criar complexidade desnecessária.", "content": "Uma aplicação pequena também pode ter responsabilidades claras. Comece separando dados, regras e apresentação.\n\nQuando uma nova necessidade chegar, observe quais partes realmente precisam mudar. Isso ajuda a identificar limites naturais e a evitar abstrações prematuras.", "created_at": date(2026, 1, 15), "author": "Equipe editorial fictícia"},
    {"pk": 2, "title": "Testes que explicam o produto", "category": "Qualidade", "resumo": "Transforme requisitos importantes em verificações que possam ser repetidas.", "content": "Um bom teste descreve um comportamento observável. Defina o estado inicial, execute uma ação e confira a resposta esperada.\n\nPriorize cenários de negócio importantes, entradas inválidas e limites.", "created_at": date(2026, 1, 14), "author": "Equipe editorial fictícia"},
    {"pk": 3, "title": "Da ideia ao primeiro protótipo", "category": "Produto", "resumo": "Um roteiro para transformar uma hipótese em algo que possa ser avaliado.", "content": "Escolha um problema específico. Descreva quem precisa resolvê-lo e qual resultado seria útil.\n\nConstrua o menor fluxo possível, teste a hipótese e registre o aprendizado antes de ampliar o escopo.", "created_at": date(2026, 1, 13), "author": "Equipe editorial fictícia"},
)
