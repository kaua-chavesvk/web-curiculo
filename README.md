# Kauã Chaves · Currículo e portfólio

**Português** · [English](README.en.md)

Portfólio bilíngue de um estagiário de TI e estudante de Análise e Desenvolvimento de Sistemas em Fortaleza. A página apresenta experiência profissional, formação, competências com evidências e três estudos de caso de projetos pessoais.

[Endereço de produção do currículo](https://kaua-chavesvk.github.io/web-curiculo/) · [Auditoria dos projetos](docs/auditoria.md) · [Matriz de evidências](docs/evidencias.md) · [Validação local](docs/validacao.md)

![Página inicial em português, em uma janela de desktop](docs/desktop.webp)

[Captura em tela de celular](docs/mobile.webp)

## Arquitetura

HTML estático em português e inglês. Python e Jinja renderizam páginas completas durante o build. ReportLab usa os mesmos dados para gerar os dois currículos A4. JavaScript no navegador cuida do tema e do filtro de competências. A navegação, os estudos de caso, a matriz completa e o download funcionam com JavaScript desativado.

Os links internos são relativos. As páginas de casos têm arquivos HTML próprios. As URLs canônicas, o sitemap e os metadados sociais usam o caminho de publicação `/web-curiculo/`. O servidor de produção só precisa servir arquivos.

| Caminho | Conteúdo |
|---|---|
| `data/profile.json` | Identidade, contatos, formação, experiência e campos opcionais |
| `data/projects.json` | Fichas bilíngues, estudos de caso e arquivos-fonte identificados por commit |
| `data/activity.json` | Retrato dos repositórios públicos selecionados, obtido pela API do GitHub |
| `templates/`, `data/icons.json` | Componentes Jinja, textos de interface e diagramas SVG |
| `scripts/` | Geração de HTML, sitemap, PDFs, atividade e pacote de publicação |
| `assets/` | Superfícies gráficas, capturas reais, retrato e PDFs |
| `casos/`, `en/`, `index.html`, `evidencias.html` | Saídas estáticas versionadas |
| `tests/`, `.github/workflows/` | Verificações no navegador e preparação do artefato Pages |

## Abrir e executar

Para visualizar a versão versionada, execute no diretório do projeto e abra o endereço local. O comando também funciona na pasta extraída do pacote do site.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

A página inicial fica em [localhost:8000](http://localhost:8000/). Para conferir o prefixo original, inicie o servidor no diretório pai e abra `/web-curiculo/`.

## Atualizar o cargo

Altere as duas traduções de `role` e `title` em `data/profile.json`. Revise o resumo, execute `python scripts/build.py` e confira os dois PDFs e as páginas iniciais. Inclua os arquivos gerados na mesma revisão. Para instalar o ambiente verificado pela CI, use `python -m pip install --require-hashes -r requirements.lock`. Ao mudar uma dependência, atualize o lock com as versões transitivas e hashes publicados no PyPI.

## Editar e reconstruir

Use Python 3.13 ou 3.14 e Node.js 24 para as ferramentas de desenvolvimento.

```sh
python -m venv .venv
# PowerShell: .\.venv\Scripts\Activate.ps1
# Bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
npm ci
npx playwright-core install chromium
npm run lint
npm test
```

Para testar com um Chrome já instalado, defina `CHROME_PATH` com o caminho do executável. Alterações nos JSONs e templates devem ser acompanhadas pelos arquivos estáticos e PDFs regenerados.

**Experiência profissional.** O titular confirmou o estágio de TI na Metroman desde maio de 2026. Em `data/profile.json`, `employer` contém a empresa, `start` contém o mês e o ano nos dois idiomas e `duties` reúne as atribuições. Use `outcomes` para resultados confirmados. Os textos localizados têm as chaves `pt` e `en`. O endereço de LinkedIn depende de confirmação. Certificações e níveis de idiomas permanecem sem registros. Python está em estudo conforme o currículo anterior.

**Atualizar atividade.** Execute `python scripts/activity.py` antes do build para atualizar o retrato dos repositórios públicos selecionados. A consulta é feita no ambiente de build. Em caso de erro ou resposta incompleta, o script preserva o retrato anterior. Visitantes recebem HTML pronto.

**Atualizar evidências.** Cada funcionalidade aponta para um caminho e um SHA. Ao revisar um projeto, confira a implementação naquela revisão, revise os textos nos dois idiomas e regenere o site. A documentação de autoria do Trilha identifica onde houve auxílio do Codex.

## Imagens e publicação

As capturas de projetos vêm de `agendafacil/docs/agenda.png`, `processo-seletivo/docs/funil.png` e `equipedesk/artifacts/workspace-kanban-dark-desktop.png`. Exibem ambientes de demonstração e foram convertidas em WebP. O avatar vem do retrato já público no currículo.

A CI valida dependências, renderiza o site, testa e prepara um artefato para GitHub Pages. Para preparar o mesmo diretório localmente, execute `python scripts/stage.py`; o resultado fica em `.reports/site/`. O workflow tem permissão de leitura do conteúdo e não contém etapa de deploy. A incorporação na branch de produção e a publicação dependem da autorização do titular.
