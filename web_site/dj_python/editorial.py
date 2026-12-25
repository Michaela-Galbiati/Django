"""Supplemental editorial notes for the synthetic public sample catalogue.

Sources are primary documents; quotation strings are short excerpts from the named
document. Illustrations are conceptual originals, not screenshots or client data.
"""
EDITION = {
  1: ('Blocos isométricos de responsabilidades encaixados em camadas.',
      'Tim Peters — PEP 20: The Zen of Python', 'https://peps.python.org/pep-0020/',
      'Simple is better than complex.', 'O simples é melhor do que o complexo.',
      'Em um catálogo de artigos, por exemplo, a lógica de publicação pertence a uma regra clara, e o template deve apenas apresentar o resultado. Se o formulário e a API precisarem do mesmo critério, centralizá-lo evita divergências.\n\nUma revisão útil é desenhar o fluxo de uma operação e perguntar: o que muda quando a regra de negócio muda? O que muda quando apenas o visual muda? Separar esses motivos de alteração ajuda a manter a arquitetura proporcional ao problema.'),
  2: ('Painel de verificações com estados esperados e concluídos.',
      'Django — Writing your first Django app, part 5', 'https://docs.djangoproject.com/en/5.2/intro/tutorial05/',
      None, None, 'Para uma busca, experimente registrar um termo presente no título, outro ausente e outro que só existe em texto não publicado. O teste precisa confirmar os resultados corretos, bem como a ausência dos resultados indevidos.\n\nA documentação do Django apresenta testes automatizados como forma de repetir verificações quando o código muda. Uma suíte pequena, executada a cada alteração, cria um vocabulário concreto entre desenvolvimento e produto.'),
  3: ('Rascunho de interface transformado em protótipo móvel.',
      'GOV.UK Service Manual — How the alpha phase works', 'https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works',
      None, None, 'Imagine uma hipótese de que filtros mais claros tornam uma pesquisa de conteúdo menos trabalhosa. Um protótipo navegável com algumas amostras já permite observar se a pessoa entende as categorias, aplica um filtro e identifica como limpá-lo.\n\nO manual do GOV.UK recomenda explorar soluções e testar ideias na fase alfa. Não confunda a evidência de que um fluxo funciona com a comprovação de que a solução está pronta para produção.'),
  4: ('Duas interfaces conectadas por mensagens de entrada e resposta.',
      'OpenAPI Initiative — OpenAPI Specification', 'https://spec.openapis.org/oas/latest.html',
      None, None, 'Um contrato documentado permite que equipes discutam uma mudança sem depender da implementação. A especificação OpenAPI descreve interfaces HTTP de maneira independente de linguagem. Projete exemplos de sucesso e falha, parâmetros e esquemas de resposta.\n\nEm uma revisão de compatibilidade, considere campos que mudam de significado e não apenas os que mudam de nome. Um campo opcional novo pode ser aceitável para um consumidor e problemático para outro que valide a estrutura estritamente.'),
  5: ('Painel conceitual com gráfico e sinais de telemetria ilustrativos.',
      'OpenTelemetry — Observability primer', 'https://opentelemetry.io/docs/concepts/observability-primer/',
      None, None, 'A documentação OpenTelemetry descreve métricas, logs e traces como sinais complementares. Para investigar uma requisição lenta, um trace ajuda a dividir a jornada em operações; as métricas fornecem contexto agregado e os logs podem explicar eventos específicos.\n\nDefina um identificador que conecte operações sem expor dados sensíveis. Use uma pergunta concreta para avaliar se o conjunto de sinais é suficiente: qual etapa mudou e em que condições?'),
  6: ('Escada de pequenos blocos com trajetória crescente.',
      'Autores do Manifesto Ágil — Princípios por trás do Manifesto', 'https://agilemanifesto.org/iso/ptbr/principles.html',
      'Software funcionando é a medida primária de progresso.', None, 'Uma equipe pode começar pelo menor caminho completo: pesquisar, abrir um artigo e retornar ao catálogo. Depois, incorpora filtros ou paginação conforme os problemas observados. O avanço não se mede pela quantidade de tarefas concluídas, mas pelo comportamento entregue e verificável.\n\nRegistre o resultado de cada ciclo e sua limitação. Isso ajuda a distinguir o que foi construído, o que foi validado e o que ainda é hipótese.'),
  7: ('Conexões entre componentes com verificações independentes.',
      'Django — Writing and running tests', 'https://docs.djangoproject.com/en/5.2/topics/testing/overview/',
      None, None, 'Um exemplo é testar uma rota de artigo com uma publicação e um rascunho no banco de teste. A verificação passa pelo roteamento, consulta de dados, regra de visibilidade e resposta HTTP. Se a rota de rascunho retorna 404, o teste documenta a integração entre camadas.\n\nO ambiente deve ser reproduzível. A documentação do Django descreve a criação de um banco de teste separado, evitando que cenários automatizados alterem dados do serviço real.'),
  8: ('Registros migrando de três grupos para uma estrutura de destino.',
      'Django — How to create database migrations', 'https://docs.djangoproject.com/en/5.2/howto/writing-migrations/',
      None, None, 'Se uma coluna passa a ser obrigatória, planeje primeiro a estratégia para os registros existentes. Faça amostras sintéticas: casos sem valor, valores duplicados, formatos inválidos. Valide quantidades e invariantes antes e depois da transformação.\n\nA documentação Django diferencia operações de esquema e migrações de dados. Em sistemas maiores, considere a compatibilidade durante a publicação e uma recuperação que não dependa de improviso durante a mudança.'),
  9: ('Lupa editorial em torno de uma pergunta de descoberta.',
      'GOV.UK Service Manual — How the discovery phase works', 'https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works',
      None, None, 'Em vez de começar pela pergunta “você usaria nosso filtro?”, peça à pessoa que mostre como encontra uma publicação e onde perde tempo. A observação fornece contexto para a hipótese, sem apresentar uma solução como resposta já decidida.\n\nO manual do GOV.UK orienta a descoberta para estudar necessidades, contexto e restrições. A partir disso, formule o problema, critérios de sucesso e as perguntas que ainda precisam de evidências.'),
 10: ('Interface com tipografia, contraste e um controle com foco visível.',
      'W3C WAI — WCAG 2 at a Glance', 'https://www.w3.org/WAI/standards-guidelines/wcag/glance/',
      'Provide text alternatives for non-text content.', 'Forneça alternativas textuais para conteúdo não textual.',
      'Acessibilidade começa no desenho do fluxo: imagens informativas precisam de alternativas significativas; elementos decorativos podem ser ignorados pelo leitor de tela. Formulários devem explicar o que solicitam e os controles precisam exibir o foco.\n\nO resumo WCAG do W3C organiza orientações em princípios de percepção, operação, compreensão e robustez. Percorrer a própria interface apenas com teclado é uma boa verificação inicial, sem substituir uma avaliação completa de acessibilidade.'),
 11: ('Registro de decisão com contexto, alternativas e decisão.',
      'Michael Nygard — Documenting Architecture Decisions (2011)', 'https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions',
      None, None, 'Um exemplo de ADR registra a escolha de uma aplicação modular antes de separar serviços. O contexto pode ser uma equipe pequena; alternativas incluem microserviços e modularização interna. Registre a decisão, benefícios, limites e condições de reavaliação.\n\nNygard propõe arquivos curtos para decisões arquiteturalmente significativas. Documentar consequências positivas e negativas permite que alguém retome a conversa quando os requisitos mudarem.'),
 12: ('Gráfico vetorial de evolução de indicadores; dados meramente ilustrativos.',
      'GOV.UK Service Manual — How to set performance metrics for your service', 'https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service',
      None, None, 'Em um serviço de leitura, uma métrica pode representar a proporção de buscas que obtiveram ao menos um resultado. Defina numerador, denominador e intervalo. Essa taxa não comprova que a pessoa encontrou o conteúdo desejado; combine observação com feedback.\n\nO manual do GOV.UK recomenda indicadores que respondam se o serviço está funcionando, contextualizados pelas necessidades das pessoas. A lista de métricas deve nascer do objetivo de uma melhoria e não da facilidade de extrair números.'),
}

def enrich(post):
    alt, name, url, quote, translation, extra = EDITION[post['pk']]
    return dict(post, art=f'editorial/art/{post["pk"]:02d}.svg', art_alt=alt,
                source_name=name, source_url=url, quote=quote, quote_translation=translation,
                content=post['content']+'\n\n'+extra)
