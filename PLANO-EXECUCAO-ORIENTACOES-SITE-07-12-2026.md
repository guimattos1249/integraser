# Plano de execução das orientações do site — 07/12/2026

## Objetivo e escopo

Este plano cruza o documento **“Site - orientações para montagem - Espaço IntegraSer (07-12-2026).docx”** com a implementação atual do site.

O site não foi alterado durante esta análise. Este arquivo apenas registra o que deverá ser feito, em qual ordem, quais arquivos serão afetados e quais informações precisam ser confirmadas antes da publicação.

## Diagnóstico resumido

O trabalho é maior do que uma simples troca de textos. As orientações exigem:

1. reorganizar a navegação de todas as páginas;
2. atualizar e ampliar a página inicial;
3. criar uma página nova de Serviços;
4. retirar “Áreas de atuação” da página Equipe e reaproveitar esse conteúdo em Serviços;
5. substituir as cinco apresentações da equipe;
6. transformar a página Identidade em “Quem somos”;
7. padronizar e completar o rodapé em todas as páginas;
8. atualizar SEO, domínio, links internos, sitemap e testes automatizados.

O documento Word tem 10 páginas, não contém comentários nem alterações rastreadas. Os destaques amarelos e textos entre colchetes são pendências editoriais e **não podem ser publicados sem confirmação**.

## Mapa do site atual e impacto

| Área atual | Situação encontrada | Alteração necessária | Arquivos principais |
| --- | --- | --- | --- |
| Menu global | Tem 7 links textuais: Início, Especialidades, Nossa abordagem, Nossa equipe, Áreas de atuação, Identidade e Dúvidas | Passar para: Início, Serviços, Equipe, Quem somos e Dúvidas; manter os botões de WhatsApp e mapa | `index.html`, `colaboradores.html`, `identidade-corporativa.html`, nova página de Serviços |
| Abertura da home | Texto e CTA ainda apontam para “especialidades” | Trocar linha pequena e texto; manter o título; renomear CTA do WhatsApp e fazer o segundo botão abrir Serviços | `index.html` |
| Terapias especializadas | Quatro cartões genéricos em `#especialidades` | Renomear para “Nossos serviços”, substituir os textos, acrescentar responsáveis e botão “Ver todos os serviços” | `index.html`, `styles.css` |
| Perícias e palestras | Não existe na home | Criar nova dobra, logo após Serviços, com dois cartões e CTAs para WhatsApp | `index.html`, `styles.css` |
| Nosso jeito de cuidar | Já existe em `#abordagem` | Preservar a seção, mas removê-la do menu | `index.html` e menus globais |
| Integração Sensorial | Existe, mas sem os três sinais de alerta solicitados | Manter o texto atual e inserir “Quando vale conversar” antes do botão | `index.html`, `styles.css` |
| FAQ | Existem 4 perguntas visíveis e 4 perguntas no JSON-LD | Trocar “especialidade” por “serviço” na primeira e acrescentar 4 perguntas; manter HTML e JSON-LD sincronizados | `index.html` |
| Avaliações | Carrossel, fallback local e avaliações do Google já implementados | Preservar sem alteração de conteúdo | `index.html`, `reviews.json`, `script.js` |
| Contato da home | Tem WhatsApp e referência ao bairro | Acrescentar e-mail, Instagram e horário confirmado do Google Meu Negócio | `index.html`, possivelmente `styles.css` |
| Equipe | Cinco perfis na ordem correta e com as fotos atuais | Trocar as cinco apresentações, registros, etiquetas e formações; remover “Dra.” do perfil de Ana Elisa e do texto alternativo da foto; manter ordem e fotos | `colaboradores.html`, `colaboradores.css` |
| Áreas de atuação | Seção `#atuacao` com itens 01 a 07 no final da Equipe | Mover/reaproveitar o conteúdo em Serviços e remover a seção inteira da Equipe, inclusive abertura e nota sobre o CREFITO | `colaboradores.html`, `colaboradores.css`, nova página de Serviços |
| Identidade | Página com propósito, missão, visão, 7 valores e explicação do logotipo | Transformar em “Quem somos”, retirar missão, visão, valores e explicação da marca e aplicar o novo texto | `identidade-corporativa.html`, `identidade-corporativa.css` ou novos nomes definidos para a rota |
| Fotos do espaço | As fotos de ambiente encontradas incluem pessoas | A dobra “Nosso espaço” depende de 3 a 6 novas fotos das salas, sem pessoas; se não forem entregues, não criar a dobra | `assets/` e página Quem somos |
| Rodapé | Conteúdo varia entre as três páginas e não tem bloco empresarial completo | Padronizar navegação e acrescentar razão social, CNPJ, responsável técnica, contato, Instagram e aviso de imagens ilustrativas | Todos os HTML e `styles.css` |
| SEO e publicação | Canonicals e dados estruturados ainda usam `DOMINIO-DO-SITE.example`; sitemap só conhece 3 páginas | Registrar/configurar domínio, incluir novas rotas, atualizar títulos, metadados, JSON-LD, sitemap e robots | Todos os HTML, `sitemap.xml`, `robots.txt`, `SEO-CONFIG.md` |
| Validações | Scripts testam uma lista fixa de 3 páginas | Incluir Serviços e a rota definitiva de Quem somos; acrescentar verificações dos novos links e componentes | `scripts/validate-site.js`, `scripts/browser-smoke.js` |

## Pendências que precisam ser resolvidas antes da implementação final

### Conteúdo obrigatório

- Domínio oficial escolhido pela Ana Elisa.
- Dias e horários de atendimento, iguais aos publicados no Google Meu Negócio.
- Endereço oficial a publicar: **“775 e 787” ou somente “787”**. O site atual usa “775 e 787” no HTML, FAQ, rodapés e dados estruturados.
- Elisyane: sobrenome e número do CRFa.
- Patrícia: número do CRP e a frase complementar sobre tempo de atendimento e demandas mais frequentes.
- Claudia: número do CRP.
- Ana Elisa: validar a forma exata de apresentar o registro nº 3141 da certificação CLASI.
- Confirmar se Elisyane atende adultos antes de publicar o cartão “Fonoaudiologia: voz e comunicação” no bloco Adultos e idosos.
- Ingrid: decidir se “massagem desportiva” e “massagem modeladora” permanecem.
- De 3 a 6 fotos das salas sem pessoas, caso a dobra “Nosso espaço” deva entrar.
- Aprovação final da Ana Elisa e aprovação individual da apresentação de cada profissional.

### Decisões técnicas/editoriais

- Definir a URL da página “Quem somos”. Recomendação: usar `quem-somos.html` e manter uma solução de compatibilidade para acessos antigos a `identidade-corporativa.html`.
- Definir a URL da nova página como `servicos.html`.
- Definir mensagens pré-preenchidas distintas nos links de WhatsApp para “Falar sobre uma perícia” e “Pedir uma proposta”, para facilitar a triagem.
- Decidir se a rota antiga `identidade-corporativa.html` será mantida como página compatível, redirecionada ou substituída. Em qualquer opção, canonical, sitemap e links internos devem apontar para uma única URL oficial.

## Plano de execução dividido em tarefas

### Tarefa 1 — Fechar conteúdo e decisões de publicação

**Objetivo:** impedir que textos provisórios, colchetes ou dados inconsistentes cheguem ao site.

**Ações:**

- obter todas as confirmações listadas na seção de pendências;
- registrar a redação final aprovada de cada perfil;
- confirmar endereço, horários e domínio;
- decidir as URLs de Serviços e Quem somos;
- confirmar quais fotos poderão ser publicadas e se possuem autorização de uso;
- preparar uma lista única de dados empresariais para reutilização no rodapé e no JSON-LD.

**Critério de conclusão:** nenhum texto destinado à publicação contém colchetes, realce amarelo ou alternativa não decidida.

### Tarefa 2 — Definir a arquitetura global e atualizar a navegação

**Objetivo:** estabelecer a navegação final antes de criar ou mover conteúdo.

**Ações:**

- criar/confirmar as rotas `servicos.html` e `quem-somos.html`;
- aplicar em todas as páginas a ordem: **Início → Serviços → Equipe → Quem somos → Dúvidas**;
- fazer “Dúvidas” apontar para `index.html#duvidas` fora da home;
- remover do menu os links “Nossa abordagem” e “Áreas de atuação”, sem remover a dobra “Nosso jeito de cuidar” da home;
- manter os botões de WhatsApp e mapa;
- definir corretamente `aria-current="page"` em cada página;
- revisar o comportamento do menu em desktop, tablet e celular após a mudança de quantidade e largura dos itens.

**Arquivos:** `index.html`, `colaboradores.html`, página de Serviços, página Quem somos, `styles.css`, `script.js` apenas se o comportamento do menu exigir ajuste.

**Critério de conclusão:** todas as páginas mostram a mesma navegação, os links chegam ao destino correto e existe exatamente um `aria-current="page"` por página.

### Tarefa 3 — Criar a página Serviços

**Objetivo:** concentrar a oferta completa, organizada por público, e substituir a seção “Áreas de atuação” da Equipe.

**Estrutura obrigatória:**

- topo: “Nossos serviços” e texto de orientação;
- bloco A — Crianças e adolescentes: 4 cartões;
- bloco B — Adultos e idosos: 6 cartões;
- bloco C — Escolas, empresas e órgãos públicos: 1 cartão;
- bloco D — Famílias, advogados e Justiça: 1 cartão.

**Ações:**

- criar os 12 cartões com o nome de quem conduz;
- reutilizar, nos cartões de Terapia Ocupacional, os textos e focos de intervenção dos itens atuais 01 a 05;
- juntar os itens atuais 04 e 05 no cartão “saúde mental e retomada da rotina”;
- reaproveitar o item atual 06 em “Palestras, treinamentos e consultorias” com o novo título e texto;
- substituir o item atual 07 pelo conteúdo completo de “Perícias Judiciais e Extrajudiciais”;
- usar componentes expansíveis para os detalhes e focos de intervenção, acessíveis por toque, teclado e leitor de tela;
- adicionar os CTAs de WhatsApp indicados;
- criar metadados, Open Graph, canonical, breadcrumb e dados estruturados coerentes com a nova página;
- criar estilos próprios ou reaproveitáveis sem depender de classes que deixarão de existir na Equipe.

**Arquivos prováveis:** novo `servicos.html`, novo `servicos.css` ou ampliação controlada de `styles.css`, `script.js` se necessário, `colaboradores.html` como fonte do conteúdo atual.

**Critério de conclusão:** os quatro blocos e 12 cartões aparecem na ordem do documento; todos os detalhes abrem com clique, toque e teclado; todos os responsáveis e CTAs estão corretos.

### Tarefa 4 — Remover Áreas de atuação da página Equipe

**Objetivo:** concluir a migração de conteúdo sem duplicidade.

**Ações:**

- somente depois de validar Serviços, remover de `colaboradores.html` a seção `#atuacao` inteira;
- remover o parágrafo de abertura, a imagem da seção e a nota sobre regulamentação/CREFITO, conforme o documento;
- remover estilos de `colaboradores.css` que ficarem sem uso, preservando os estilos necessários aos perfis;
- trocar todos os links antigos para `#atuacao` pelo destino da nova página de Serviços.

**Critério de conclusão:** não existe conteúdo duplicado entre Equipe e Serviços e nenhum link interno aponta para `#atuacao`.

### Tarefa 5 — Atualizar a página inicial

**Objetivo:** aplicar as mudanças da Parte 2 sem alterar as dobras marcadas como “não muda”.

**Ações por dobra:**

1. **Abertura:** trocar a linha pequena e o texto; manter “Desenvolver, integrar e florescer”; usar os botões “Falar com a equipe no WhatsApp” e “Ver nossos serviços”.
2. **Quando diferentes saberes se encontram:** preservar como está.
3. **Serviços:** trocar eyebrow, título e os quatro cartões; inserir responsáveis; acrescentar “Ver todos os serviços”.
4. **Perícias e palestras:** criar nova dobra com dois cartões e dois CTAs para WhatsApp.
5. **Nosso jeito de cuidar:** preservar como está.
6. **Integração Sensorial de Ayres®:** preservar o texto e acrescentar “Quando vale conversar” com três sinais e a observação “Cada caso precisa de avaliação”.
7. **Dúvidas frequentes:** manter as quatro perguntas, trocar “especialidade” por “serviço” na primeira e acrescentar as quatro novas perguntas e respostas.
8. **Avaliações do Google:** preservar HTML, dados locais e comportamento do carrossel.
9. **Contato:** manter o conteúdo existente e acrescentar e-mail, Instagram e horários confirmados.

**Cuidados técnicos:**

- atualizar o FAQ visível e o `FAQPage` em JSON-LD com exatamente o mesmo conteúdo;
- trocar os links atuais `#especialidades` por `servicos.html` quando a intenção for abrir a página completa;
- manter `#especialidades` apenas se o identificador continuar sendo necessário para compatibilidade, ou renomeá-lo com atualização de todas as referências;
- não alterar as citações das avaliações, mesmo quando contiverem “Dra.”, pois o documento orienta preservar as avaliações do Google.

**Arquivos:** `index.html`, `styles.css`; `script.js` somente se os novos componentes exigirem comportamento adicional.

**Critério de conclusão:** ordem das dobras preservada, nova dobra na posição correta, oito perguntas no FAQ e nenhum conteúdo provisório publicado.

### Tarefa 6 — Atualizar a página Equipe

**Objetivo:** substituir as cinco apresentações sem mudar ordem ou fotos.

**Ações:**

- aplicar o formato comum: nome, profissão/registro, parágrafo curto, até quatro etiquetas e formação expansível;
- manter a ordem Ana Elisa, Elisyane, Patrícia, Claudia e Ingrid;
- remover “Dra.” do nome de Ana Elisa, do `alt` da imagem, dos rótulos de acessibilidade e do `honorificPrefix` nos dados estruturados;
- não remover “Dra.” de textos de avaliações do Google, pois são citações preservadas;
- atualizar os dados `Person` em JSON-LD, inclusive nomes completos e registros confirmados;
- transformar as formações em componente expansível consistente e acessível;
- manter as imagens atuais e seus tamanhos responsivos;
- revisar se as descrições mais longas exigem ajustes de altura, espaçamento ou grid.

**Arquivos:** `colaboradores.html`, `colaboradores.css`, possivelmente `script.js` para o expansível.

**Critério de conclusão:** cinco perfis aprovados, até quatro etiquetas por perfil, formação operável por teclado/toque e nenhuma ocorrência indevida de “Dra.” no perfil de Ana Elisa.

### Tarefa 7 — Transformar Identidade em Quem somos

**Objetivo:** substituir integralmente o conteúdo institucional conforme a Parte 5.

**Ações:**

- trocar o título da página, menu, breadcrumb, metadados e dados estruturados para “Quem somos”;
- remover as seções atuais de Missão, Visão, sete valores e explicação do logotipo;
- criar, na ordem: Quem somos, Como começou, Nosso espaço, Nosso propósito, No que acreditamos e CTA final;
- inserir os dois botões: “Conversar com a equipe” e “Conhecer nossa equipe”;
- criar a dobra visual “Nosso espaço” apenas se forem entregues de 3 a 6 fotos sem pessoas;
- caso não haja fotos adequadas, omitir toda a dobra, como orientado;
- ajustar ou substituir `identidade-corporativa.css`, removendo regras sem uso;
- se a URL mudar, garantir compatibilidade com a rota antiga e atualizar todos os links.

**Arquivos:** `identidade-corporativa.html` ou novo `quem-somos.html`, `identidade-corporativa.css` ou novo `quem-somos.css`, `assets/`, todos os links que apontam para a página antiga.

**Critério de conclusão:** não restam no conteúdo público as antigas seções de missão, visão, sete valores ou explicação do logotipo; a rota oficial e os metadados dizem “Quem somos”.

### Tarefa 8 — Padronizar e completar o rodapé

**Objetivo:** fazer todas as páginas exibirem os dados empresariais e a navegação final.

**Ações:**

- manter o mapa e a assinatura atuais;
- trocar a navegação pelos nomes novos;
- acrescentar razão social e CNPJ;
- acrescentar responsável técnica e CREFITO;
- aplicar o endereço aprovado;
- acrescentar telefone, e-mail e Instagram com links clicáveis;
- acrescentar “Imagens meramente ilustrativas.”;
- eliminar as diferenças atuais entre os rodapés das três páginas e aplicar o mesmo padrão à nova página Serviços.

**Arquivos:** todos os HTML e `styles.css`.

**Critério de conclusão:** todas as páginas contêm o mesmo conjunto de informações, com dados confirmados e links válidos.

### Tarefa 9 — Atualizar SEO, dados estruturados e domínio

**Objetivo:** alinhar busca, compartilhamento e publicação à nova arquitetura.

**Ações:**

- registrar o domínio no CNPJ da empresa e garantir à Ana Elisa acesso à conta, DNS, repositório e hospedagem;
- substituir `https://DOMINIO-DO-SITE.example` pelo domínio oficial em canonicals, Open Graph, Twitter Cards e JSON-LD;
- configurar o domínio na hospedagem/GitHub Pages e habilitar HTTPS;
- aplicar os títulos exatos solicitados:
  - `Serviços | Espaço IntegraSer Guaratinguetá`;
  - `Equipe | Espaço IntegraSer Guaratinguetá`;
  - `Quem somos | Espaço IntegraSer Guaratinguetá`;
- usar a descrição aprovada: “Terapia Ocupacional, Psicologia e Fonoaudiologia em Guaratinguetá para crianças, adolescentes e adultos. Perícias, palestras e treinamentos.”;
- revisar se essa descrição será a meta description da home e/ou a descrição do Perfil da Empresa no Google; são canais diferentes e ambos devem ser atualizados conscientemente;
- atualizar `LocalBusiness`, `WebSite`, `WebPage`, `Person`, `BreadcrumbList` e `FAQPage` para conteúdo, endereço e URLs finais;
- incluir Serviços e Quem somos no `sitemap.xml`, retirar a rota antiga se houver redirecionamento e atualizar `lastmod`;
- atualizar `robots.txt` e `SEO-CONFIG.md`;
- solicitar indexação e enviar o sitemap no Google Search Console após publicar.

**Arquivos:** todos os HTML, `sitemap.xml`, `robots.txt`, `SEO-CONFIG.md`, configuração do GitHub Pages/DNS.

**Critério de conclusão:** não existe `DOMINIO-DO-SITE.example` no projeto, todas as páginas têm canonical único e o sitemap responde no domínio oficial.

### Tarefa 10 — Migrar links e manter compatibilidade

**Objetivo:** eliminar links quebrados após mover seções e renomear páginas.

**Ações:**

- localizar todas as ocorrências de `#especialidades`, `#atuacao` e `identidade-corporativa.html`;
- fazer links de “Especialidades” e “Áreas de atuação” apontarem para Serviços;
- atualizar CTA da abertura, menus, rodapés, breadcrumbs, canonicals, sitemap e dados estruturados;
- preservar ou redirecionar URLs antigas que já possam ter sido compartilhadas;
- conferir links de WhatsApp, mapa, telefone, e-mail e Instagram;
- verificar se cada CTA tem texto acessível e, quando abrir nova aba, aviso e `rel="noopener noreferrer"`.

**Critério de conclusão:** a varredura de referências antigas não encontra links inválidos e a navegação funciona a partir de todas as páginas.

### Tarefa 11 — Atualizar testes e fazer conferência final

**Objetivo:** validar conteúdo, acessibilidade, responsividade e publicação.

**Ações:**

- incluir todas as páginas finais nas listas de `scripts/validate-site.js` e `scripts/browser-smoke.js`;
- testar desktop, tablet e celular, com atenção ao menu e aos cartões expansíveis;
- confirmar que o menu não quebra linha nem gera overflow horizontal;
- confirmar que todos os cartões abrem com clique, toque, Enter e Espaço;
- testar foco visível, ordem de tabulação, estados `aria-expanded`/`open`, títulos H1 e imagens;
- validar HTML, JSON-LD, links internos, imagens e IDs duplicados;
- testar a home sem JavaScript para garantir conteúdo essencial e avaliações de fallback;
- validar modo de movimento reduzido;
- procurar no projeto inteiro por colchetes editoriais, textos amarelos transcritos, domínio provisório, links antigos e dados não confirmados;
- fazer revisão editorial da Ana Elisa e aprovação de cada profissional;
- só então publicar e executar uma verificação pós-publicação no domínio real.

**Arquivos:** `scripts/validate-site.js`, `scripts/browser-smoke.js` e todos os arquivos alterados nas tarefas anteriores.

**Critério de conclusão:** validações estáticas e de navegador passam; não há overflow em 320 px; não há links quebrados, placeholders ou dados pendentes; aprovações registradas.

## Ordem recomendada e dependências

1. Tarefa 1 — conteúdo e decisões.
2. Tarefa 2 — arquitetura e navegação.
3. Tarefa 3 — página Serviços.
4. Tarefa 4 — remoção de Áreas de atuação, somente após validar a migração.
5. Tarefas 5, 6 e 7 — home, Equipe e Quem somos; podem avançar em paralelo depois do fechamento do conteúdo.
6. Tarefa 8 — rodapé global.
7. Tarefas 9 e 10 — SEO, domínio e migração de links.
8. Tarefa 11 — conferência, aprovações e publicação.

## Checklist de aceite final

- [ ] Menu final aplicado em todas as páginas.
- [ ] Página Serviços criada com 4 blocos e 12 cartões.
- [ ] Seção `#atuacao` removida da Equipe somente após a migração.
- [ ] Home atualizada, com nova dobra de perícias e palestras.
- [ ] FAQ visível e JSON-LD com 8 perguntas sincronizadas.
- [ ] Avaliações do Google preservadas.
- [ ] Cinco perfis atualizados e aprovados.
- [ ] Página Quem somos substitui o conteúdo antigo.
- [ ] Dobra “Nosso espaço” publicada apenas com fotos adequadas; caso contrário, omitida.
- [ ] Rodapé empresarial completo e consistente.
- [ ] Endereço e horários confirmados.
- [ ] Domínio oficial configurado com HTTPS e acesso da Ana Elisa.
- [ ] Canonicals, metadados, JSON-LD, sitemap e robots atualizados.
- [ ] Nenhum link aponta para `#especialidades` ou `#atuacao` de forma incorreta.
- [ ] Nenhum colchete, placeholder ou texto pendente publicado.
- [ ] Testes estáticos, responsivos, de teclado e de navegador aprovados.

## Arquivos que provavelmente serão criados, alterados ou substituídos

**Novos:**

- `servicos.html`;
- `servicos.css` (se os estilos não forem incorporados com segurança aos existentes);
- `quem-somos.html` e/ou `quem-somos.css`, conforme a decisão de rota.

**Alterados:**

- `index.html`;
- `styles.css`;
- `colaboradores.html`;
- `colaboradores.css`;
- `identidade-corporativa.html` e `identidade-corporativa.css`, caso a rota antiga seja mantida;
- `script.js`, se necessário para novos expansíveis;
- `sitemap.xml`;
- `robots.txt`;
- `SEO-CONFIG.md`;
- `scripts/validate-site.js`;
- `scripts/browser-smoke.js`;
- `assets/`, apenas se forem recebidas as novas fotos das salas.

**Preservados em conteúdo, salvo ajustes técnicos de links/metadados:**

- `reviews.json`;
- avaliações visíveis e fallback local da home;
- imagens e identidade visual existentes, exceto pela inclusão opcional das fotos das salas.
