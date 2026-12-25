# Editorial | Django CMS

Case educacional de Michaela Galbiati. Evolução de um pequeno projeto Django com modelo `Post` para uma experiência editorial: catálogo paginado, busca por título e resumo, páginas de categorias, arquivo por ano/mês e leitura de artigos com recomendações relacionadas. O painel administrativo local permite criar, editar, publicar e remover conteúdo.

## Dois modos, dois propósitos

| Local | Demo hospedada |
|---|---|
| Django ORM + SQLite novo | Django WSGI, conteúdo sintético em memória |
| Admin autenticado e CRUD | Somente leitura; sem admin, upload ou gravações |
| Dados de teste gerados por seed | Doze artigos fictícios incorporados no código |

A demo não representa um CMS persistente em produção. Nenhum registro antigo é usado; os artefatos gerados, mídia, SQLite anterior e chave anterior não fazem parte da nova árvore. A migração inicial manteve o esquema de texto sem CKEditor; uma nova migração acrescenta conteúdo, categoria e publicação. Este roteiro usa exclusivamente um banco novo de demonstração, não o banco histórico.

## Executar localmente

Python 3.12, em um terminal:

```bash
cd web_site
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

Crie a senha do administrador no próprio terminal; não há credencial administrativa no projeto. A seed não apaga registros e cria apenas artigos fictícios, preservando as datas originais das amostras novas; artigos já existentes não são sobrescritos.

### Rotas públicas (ambos os modos)

- `/`: página inicial e últimas publicações com busca;
- `/artigos/`: catálogo completo, seis artigos por página, filtros preservados na paginação;
- `/categorias/`: diretório de categorias com contagens; `/categorias/Engenharia/` lista a coleção correspondente;
- `/arquivo/`: períodos com publicações, agrupados por ano e mês; `/arquivo/2025/` e `/arquivo/2025/12/` são exemplos;
- `/artigos/1/`: leitura, tempo aproximado, data e até três artigos relacionados (ID de exemplo da demo).

Somente artigos publicados são visíveis em cada rota. Categorias e períodos sem publicações retornam 404. Todas as rotas públicas aceitam somente GET/HEAD. Esta expansão não exige novas migrações nem alterações no esquema do banco.

## Verificação

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
EDITORIAL_DEMO=1 python manage.py test
EDITORIAL_DEMO=1 python manage.py collectstatic --noinput
```

No Windows PowerShell, use `$env:EDITORIAL_DEMO="1"` antes dos comandos e remova a variável ao retornar ao modo local.

## Hospedagem de demonstração

A Vercel detecta Django por `manage.py` e o ponto de entrada WSGI. Configure o diretório raiz `web_site`, Python 3.12, `EDITORIAL_DEMO=1` e opcionalmente `DJANGO_SECRET_KEY` com valor aleatório e privado. Em Vercel a demo é sempre somente leitura, inclusive sem a primeira variável. O catálogo é servido por Django, os estilos são coletados via `STATIC_ROOT` e nenhuma integração de banco é necessária. Não execute migrações ou seed na hospedagem. O uso está sujeito aos limites e condições do provedor, e não há garantia de disponibilidade ou gratuidade permanente.

Valide a página inicial, o catálogo e sua paginação, categorias, arquivo, busca, os artigos relacionados, os estilos e o bloqueio de /admin/ no ambiente publicado antes de divulgar.

**Autoria:** Michaela Galbiati · MIT


## Edição visual em vermelho

Revista editorial com carrossel de três matérias (sem reprodução automática, com
setas, seleção direta, navegação de teclado e gesto de deslizar), animações de
tipografia e leitura com barra de progresso. O site mantém o conteúdo legível
sem JavaScript e respeita preferências de movimento reduzido. As doze ilustrações
conceituais SVG são originais deste projeto; não representam dados ou telas de
clientes. O catálogo público incorpora referências primárias e três citações
breves atribuídas, com traduções identificadas. O CMS local continua aceitando
conteúdo próprio e não atribui citações por IDs de registros locais.

Para regenerar as ilustrações, execute `python scripts/create_editorial_art.py`
na raiz do repositório. Não há novas dependências de execução ou migrações.
