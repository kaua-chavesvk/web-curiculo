# Auditoria de conteúdo e implementação

Revisão de 4 de dezembro de 2026, horário de Fortaleza. A listagem autenticada e a listagem pública do GitHub identificaram seis repositórios públicos de titularidade de kaua-chavesvk. Foram examinados a árvore de arquivos, o histórico recente de commits, configurações, código de domínio, testes e documentação. Datas de push incluem outras branches; a revisão identifica o código da main examinado.

| Repositório | Criação | Push observado antes das mudanças | Revisão | Papel no portfólio |
|---|---|---|---|---|
| AgendaFácil | 02/12/2026 | 04/12/2026 | d8b6a1c | Projeto recente; reservas, disponibilidade e cancelamento implementados |
| Trilha | 19/11/2026 | 03/12/2026 | c4fc070 | Projeto recente; fluxo de recrutamento, API, demonstração e histórico |
| EquipeDesk | 13/11/2026 | 26/11/2026 | 21a4114 | Projeto recente; atendimento multiempresa, políticas e controle de versão |
| TicketNow | 25/04/2026 | 19/11/2026 | e82e808 | Projeto complementar; catálogo demonstrativo e integração opcional |
| Currículo Web | 25/04/2026 | 24/11/2026 | 872fd67 | Site estático existente, objeto da atualização |
| Perfil GitHub | 20/04/2026 | 01/12/2026 | c541c17 | Documentação pessoal e referências cruzadas |

Os seis registros retornaram `fork: false` e `archived: false`. A atividade é descrita pelas datas e revisões observadas. Um push recente, isoladamente, não informa manutenção contínua, uso em produção ou produtividade.

## Leitura técnica

- **AgendaFácil.** React usa Material UI e TanStack Query. Na API Java 21, serviços de catálogo usam JPA e a reserva usa JDBC, transação, revalidação e tratamento de conflito. A migração V4 protege contra sobreposições. Perfis, filtros JWT e cookie HttpOnly delimitam o acesso. O build local integra banco, Nginx, API e Mailpit. A CI reúne Maven, frontend e testes em Compose, com deploy condicional da main na Vercel. A configuração de produção aceita a integração Neon. A operação do banco remoto não foi inspecionada.
- **Trilha.** O serviço transacional valida a transição e registra seu histórico. A leitura com bloqueio pessimista protege a disputa pela mesma candidatura. A autorização verifica papel e vínculo com a empresa. O esquema relacional, mapeadores MapStruct e testes de domínio sustentam o caso. A CI valida Maven, dependências, demo e imagem Docker. A demonstração em memória e a aplicação com API têm endereços distintos. A documentação de segurança e o histórico de autoria identificam a participação do Codex na revisão.
- **EquipeDesk.** O App Router atende consultas e comandos por empresa. Políticas RLS limitam leituras, funções SQL validam ações e a versão protege atualizações concorrentes. Há paginação no banco, dicionários de idioma, Redis REST para limitar requisições e testes de isolamento. A documentação registra Supabase, Vercel e Upstash, com pendências de observabilidade e recuperação.
- **TicketNow.** O servidor Node consulta a Discovery API quando a chave está configurada. A apresentação estática tem catálogo e carrinho simulados. Testes cobrem modelo, servidor e publicação. Uma compra real e o estado da credencial em produção ficaram fora do escopo.
- **Currículo e perfil.** O site anterior já tinha contatos, foto, formação e versão de impressão. O perfil confirma as referências aos projetos. O titular confirmou o estágio de TI na Metroman desde maio de 2026 e descreveu as atividades de suporte, manutenção, automação e conferência fiscal. Certificações, nível de inglês e LinkedIn seguem sem confirmação.

A [matriz de 36 evidências](evidencias.md) identifica os arquivos nas revisões analisadas. Os testes dos outros projetos foram examinados como código, sem reexecução das respectivas infraestruturas. As verificações executadas no currículo estão no [relatório de validação](validacao.md).

## Aderência a oportunidades júnior

| Requisito | Situação e uso no currículo |
|---|---|
| JavaScript, TypeScript, Java, SQL, PostgreSQL | Aplicados em projetos pessoais; evidências por arquivo |
| Regras de negócio, arquitetura, concorrência e segurança | Aplicadas nos três estudos de caso |
| Docker, CI/CD e testes | Configurações e testes verificados; implantação automática condicional identificada no AgendaFácil |
| IA no desenvolvimento | Codex documentado na revisão do Trilha; refatorações, testes, documentação e captura da demo |
| Python | Em estudo, conforme currículo anterior |
| Sustentação e colaboração no emprego | O titular relata suporte a colaboradores de diferentes setores, resolução de falhas e apoio à manutenção dos sistemas internos da Metroman |
| Gestão de backlog e métodos ágeis | Sem confirmação de uso no estágio |
| Bancos e fintechs, soluções com IA | Áreas de interesse profissional |
| GCP, microsserviços, DDD, inglês intermediário, treinamento de modelos | Sem evidência suficiente para atribuição de experiência ou nível |

A apresentação mantém o estágio separado dos projetos pessoais. As telas são de demonstração. A auditoria se concentra na existência de implementações e nas decisões documentadas, sem extrapolar capacidade sob carga ou resultados econômicos.
