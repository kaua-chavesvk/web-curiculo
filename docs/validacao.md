# Validação do portfólio

Verificação local de 4 de dezembro de 2026. O site foi servido por HTTP em `/web-curiculo/` no Windows. A revisão usou o conteúdo gerado pelo build nos dois idiomas.

## Lighthouse

| Página inicial em português | Performance | Acessibilidade | Boas práticas | SEO |
|---|---:|---:|---:|---:|
| Mobile | 99 | 100 | 100 | 100 |
| Desktop | 100 | 100 | 100 | 100 |

Lighthouse 13.7.0 em Chrome headless 158. Foi realizada uma medição final em cada perfil, usando a simulação móvel padrão e o preset desktop. O servidor local não reproduz o cache, a latência e a compressão do GitHub Pages. As notas são de laboratório e variam com o ambiente.

## Verificações executadas

- Build estático dos dois idiomas, dos três estudos de caso por idioma, das duas matrizes e dos dois PDFs.
- Validação automatizada de HTML, recursos locais, destinos de navegação e fragmentos das dez páginas.
- Testes de largura em 320, 375, 390, 768, 1024, 1440 e 1920 px. As páginas mantiveram o conteúdo dentro da largura disponível.
- Link para pular a navegação, filtro de competências, persistência do tema ao navegar, alternância de idioma com preservação do estudo de caso e download dos PDFs.
- Varredura automatizada axe nas páginas iniciais em ambos os idiomas e temas. Nenhuma violação nas regras WCAG A/AA executadas. Uma avaliação completa de conformidade inclui navegação assistiva manual.
- Navegação por toque entre projeto e tradução em iPhone 13 emulado com WebKit e Pixel 7 emulado com Chromium. Aparelhos físicos ficaram fora deste teste.
- PDFs renderizados e inspecionados. Cada versão ocupa uma página A4 com texto selecionável e links.
- Os seis endereços de aplicações e demonstrações citados no briefing responderam por HTTP. O endereço da aplicação Trilha respondeu 200 em uma segunda consulta.
- Prettier, auditoria npm e pip-audit das dependências do build. As auditorias de dependências não reportaram vulnerabilidades conhecidas nesta execução.
- Os links de evidência apontam para arquivos existentes nos clones públicos, nas revisões registradas. A atividade do GitHub é estática no navegador. O código de interação usa APIs do DOM e os templates escapam dados. As imagens selecionadas mostram dados demonstrativos e o retrato já publicado pelo titular.
