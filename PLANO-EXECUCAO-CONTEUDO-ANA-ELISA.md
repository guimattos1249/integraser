# Plano de execução — conteúdo de Ana Elisa

## Status e limite desta etapa

Este documento registra o mapeamento e o plano das alterações solicitadas. Nenhum conteúdo do site foi alterado nesta etapa.

Arquivo de conteúdo afetado na execução futura: `colaboradores.html`.

Arquivos analisados que, a princípio, não precisarão de alteração:

- `colaboradores.css`: a grade de qualificações e o acordeão já aceitam novos itens e blocos; deverá apenas ser validada a altura e a leitura em telas menores.
- `script.js`: o comportamento do acordeão é genérico e não depende da quantidade atual de itens.
- `index.html` e `reviews.json`: contêm apenas avaliações e menções à profissional, sem o conteúdo institucional que será reorganizado.
- Dados estruturados no início de `colaboradores.html`: o objeto `Person` contém somente nome, cargo, imagem e vínculo com o espaço; não há formação ou área de atuação duplicada a atualizar.

## Decisões confirmadas

1. As três pós-graduações hoje reunidas em uma única frase serão apresentadas como três itens independentes.
2. O nome da formação em neurologia será alterado para **“Neurologia — visão dinâmica para terapeutas ocupacionais”**.
3. Os nomes **“Saúde Mental e Coletiva”** e **“Educação Infantil”** serão mantidos exatamente como estão até a confirmação da profissional.
4. Autismo, reabilitação psicossocial, palestras/treinamentos/consultorias e saúde do trabalhador para empresas terão blocos separados.
5. Avaliação técnica e Terapia Ocupacional Forense serão preservadas e ganharão um bloco próprio, para não desaparecerem na reorganização.
6. A NR-1 será mencionada somente no contexto de fatores de risco psicossociais relacionados ao trabalho. Ela não será descrita como norma de reabilitação psicossocial nem como certificação, serviço jurídico ou garantia de conformidade.

## Diagnóstico exato do conteúdo atual

### Perfil e formação — `colaboradores.html`, linhas 164–180

- A apresentação principal cita neurologia, saúde mental, desenvolvimento infantil e neurodesenvolvimento, mas não torna visíveis a reabilitação psicossocial nem a atuação para empresas.
- A frase da linha 165 concentra TEA e neurodesenvolvimento no atendimento clínico, sem indicar os formatos de palestra, treinamento e consultoria.
- As etiquetas das linhas 166–173 não incluem reabilitação psicossocial, saúde do trabalhador ou atuação formativa/consultiva.
- A linha 178 reúne três pós-graduações no mesmo item: “Saúde Mental e Coletiva, Educação Infantil e Neurologia direcionada a terapeutas ocupacionais”.

### Área de atuação — `colaboradores.html`, linhas 316–388

- O texto introdutório da linha 321 descreve somente o eixo clínico.
- O bloco “Neurologia infantil”, linhas 350–360, inclui TEA junto de outras condições do neurodesenvolvimento.
- O bloco “Saúde mental”, linhas 363–374, inclui reabilitação psicossocial apenas como um foco de intervenção.
- O bloco genérico “Atuação profissional”, linhas 376–387, mistura formação, palestras, treinamentos, consultorias, avaliações funcionais e atuação forense.
- Não existe um bloco dedicado a saúde do trabalhador e serviços para empresas.

## Alterações planejadas

### 1. Atualizar a apresentação resumida da profissional

Trechos afetados: `colaboradores.html`, linhas 164–173.

Objetivo: fazer o resumo refletir os eixos clínico, psicossocial, formativo e empresarial sem transformar a introdução em uma lista excessiva.

Proposta de texto para a chamada principal:

> 24 anos de experiência em Terapia Ocupacional, com atuação em neurologia adulta e infantil, autismo e neurodesenvolvimento, saúde mental e reabilitação psicossocial, além de ações formativas e consultivas para pessoas, instituições e empresas.

Proposta de texto para o parágrafo complementar:

> Seu trabalho abrange o atendimento de crianças, adolescentes e adultos, com destaque para pessoas com TEA e outras condições do neurodesenvolvimento, e também a realização de palestras, treinamentos e consultorias em autismo, saúde mental e saúde do trabalhador.

A frase seguinte sobre reabilitação funcional, processamento sensorial, habilidades, autocuidado e participação cotidiana será preservada, com ajuste apenas de ligação textual se necessário.

Etiquetas a preservar:

- Integração Sensorial de Ayres®
- Autismo e neurodesenvolvimento
- Neurologia adulta — correção gramatical do atual “Neurologia adulto”
- Neurologia infantil
- Saúde mental
- Orientação Parental

Etiquetas a acrescentar:

- Reabilitação psicossocial
- Saúde do trabalhador
- Palestras, treinamentos e consultorias

### 2. Separar as três pós-graduações

Trecho afetado: `colaboradores.html`, linha 178.

O item atual será substituído por três itens, nesta ordem:

1. `Pós-graduada em Saúde Mental e Coletiva`
2. `Pós-graduada em Educação Infantil`
3. `Pós-graduada em Neurologia — visão dinâmica para terapeutas ocupacionais`

Os demais itens de formação serão mantidos sem mudança:

- Certificação Internacional em Integração Sensorial de Ayres® nº 3141.
- Formação em Psicopedagogia Clínica e Institucional e graduação em Pedagogia.
- Pós-graduação internacional em Integração Sensorial na Terapia Ocupacional Infantil.

Exceção registrada: os dois primeiros nomes não serão expandidos, corrigidos ou interpretados até a confirmação da Ana Elisa.

### 3. Ampliar a introdução da seção “Área de atuação”

Trecho afetado: `colaboradores.html`, linha 321.

O parágrafo deverá apresentar quatro dimensões distintas:

- atendimento clínico;
- reabilitação psicossocial;
- formação e consultoria;
- saúde do trabalhador para empresas.

Proposta de texto:

> Com 24 anos de experiência, Ana Elisa atua em diferentes fases da vida, articulando cuidado clínico, reabilitação psicossocial, formação profissional e ações de saúde do trabalhador para empresas. Cada atendimento, treinamento ou consultoria é organizado conforme o público, o contexto e os objetivos definidos.

### 4. Reorganizar o acordeão de áreas de atuação

Trecho afetado: `colaboradores.html`, linhas 335–388.

O acordeão passará de quatro para oito blocos. A numeração será refeita de `01` a `08`.

#### 01 — Neurologia adulta

- Preservar o conteúdo clínico atual das linhas 339–346.
- Corrigir “Neurologia adulto” para “Neurologia adulta”.
- Manter retorno ao trabalho como objetivo possível da reabilitação neurológica; isso não substituirá o novo serviço empresarial.

#### 02 — Neurologia infantil

- Preservar paralisia cerebral, atrasos do desenvolvimento, TDC, TDAH, alterações do processamento sensorial, síndromes genéticas e outras condições neurológicas/do neurodesenvolvimento.
- Retirar TEA da enumeração de abertura, pois receberá um bloco próprio.
- Manter estimulação precoce, adaptações e recursos ligados ao desenvolvimento infantil.
- Evitar repetir neste bloco os focos específicos que forem transferidos para autismo.

#### 03 — Autismo e neurodesenvolvimento

Público explicitado: crianças, adolescentes e adultos com TEA, conforme já declarado no perfil atual.

Conteúdo a reunir neste bloco:

- processamento e regulação sensorial;
- desenvolvimento da autonomia e do autocuidado;
- brincar, participação escolar, social e cotidiana;
- adaptações e orientação parental/familiar.

Proposta de abertura:

> Acompanhamento de crianças, adolescentes e adultos com TEA, considerando o processamento sensorial, a autonomia e a participação nos contextos familiar, escolar, social e cotidiano.

#### 04 — Saúde mental

- Preservar o acompanhamento de crianças, adolescentes, adultos e idosos e as demandas já citadas: ansiedade, depressão, transtornos do humor, sofrimento psíquico e trauma.
- Manter neste bloco regulação emocional e sensorial aplicada ao cotidiano.
- Transferir para o bloco seguinte os itens específicos de reabilitação psicossocial, participação social, redes e projetos de vida.

#### 05 — Reabilitação psicossocial

Conteúdo a transferir e explicitar:

- reorganização da rotina;
- habilidades para vida independente, estudo, trabalho e lazer;
- reconstrução de vínculos, participação social e projetos de vida;
- trabalho com famílias, redes de apoio e serviços do território.

Proposta de abertura:

> Atuação voltada à autonomia, à organização da vida cotidiana, à reconstrução de vínculos e à participação social de pessoas em sofrimento psíquico ou em processos de cuidado em saúde mental.

Observação: este bloco não fará referência à NR-1, pois reabilitação psicossocial e gerenciamento de riscos ocupacionais são frentes distintas.

#### 06 — Palestras, treinamentos e consultorias

Públicos: profissionais, famílias e instituições.

Temas a apresentar sem restringir o serviço ao TEA:

- autismo e neurodesenvolvimento;
- saúde mental;
- Terapia Ocupacional, funcionalidade e participação;
- inclusão e orientação a famílias e instituições.

Proposta de abertura:

> Palestras, treinamentos e consultorias para profissionais, famílias e instituições, com conteúdos adaptados ao público e ao contexto de cada ação.

#### 07 — Saúde do trabalhador para empresas

Título planejado: **Saúde do trabalhador para empresas**.

Público: empresas, lideranças e equipes.

Conteúdo planejado:

- palestras e treinamentos sobre saúde mental e saúde do trabalhador;
- sensibilização sobre fatores de risco psicossociais relacionados ao trabalho;
- consultorias e orientações para promoção de ambientes e rotinas de trabalho mais saudáveis;
- referência contextual à NR-1 e ao Gerenciamento de Riscos Ocupacionais, sem oferta implícita de assessoria jurídica, emissão de PGR ou garantia de adequação normativa.

Proposta de abertura:

> Palestras, treinamentos e consultorias para empresas sobre saúde mental, saúde do trabalhador e fatores de risco psicossociais relacionados ao trabalho, em diálogo com as diretrizes atuais da NR-1.

Exceção de conteúdo: não serão usadas expressões como “adequação à NR-1”, “certificação NR-1”, “elaboração de PGR” ou “garantia de conformidade” sem confirmação de escopo e habilitação profissional específicos.

#### 08 — Avaliação técnica e atuação forense

Este bloco preservará os serviços que hoje estão misturados em “Atuação profissional”:

- avaliações técnicas da capacidade funcional e do desempenho ocupacional;
- atuação habilitada em Terapia Ocupacional Forense;
- auxílio a famílias e escritórios de advocacia com laudos periciais para requerimento de direitos.

A redação factual atual será preservada. Qualquer ampliação desse escopo dependerá de confirmação da profissional.

## Conteúdo que não será alterado

- Tempo de experiência informado: 24 anos.
- Registro profissional CREFITO 3/7427-TO.
- Certificação de Integração Sensorial de Ayres® e seu número.
- Formação em Psicopedagogia, graduação em Pedagogia e pós-graduação internacional já descritas separadamente.
- Conteúdo das demais profissionais.
- Avaliações de clientes.
- Imagens, identidade visual, navegação e chamadas de contato.

## Ordem de execução futura

1. Criar uma cópia textual de referência dos trechos atuais no diff do Git.
2. Separar as três pós-graduações e aplicar somente o novo nome confirmado da formação em neurologia.
3. Atualizar a apresentação resumida e as etiquetas do perfil.
4. Atualizar o texto introdutório da área de atuação.
5. Reestruturar o acordeão em oito blocos, redistribuindo o conteúdo existente antes de acrescentar os textos novos.
6. Conferir que nenhum conteúdo sobre avaliação técnica e atuação forense foi perdido.
7. Revisar a menção à NR-1 para eliminar promessa de conformidade, serviço jurídico ou confusão com reabilitação psicossocial.
8. Validar HTML, comportamento do acordeão e leitura visual em desktop e celular.
9. Revisar o diff final para confirmar que somente `colaboradores.html` foi alterado, salvo necessidade visual comprovada durante os testes.

## Critérios de aceite

- As três pós-graduações aparecem em itens separados.
- O nome “Neurologia — visão dinâmica para terapeutas ocupacionais” aparece exatamente dessa forma.
- “Saúde Mental e Coletiva” e “Educação Infantil” permanecem sem alteração nominal.
- Autismo tem bloco próprio e não aparece apenas subordinado à neurologia infantil.
- Reabilitação psicossocial tem bloco próprio e não aparece apenas como item de saúde mental.
- Palestras, treinamentos e consultorias têm bloco próprio e abrangem TEA, saúde mental e outros temas profissionais.
- Saúde do trabalhador para empresas tem bloco próprio, com referência responsável à NR-1.
- Avaliação técnica e atuação forense permanecem visíveis.
- O acordeão funciona por teclado, mouse e toque após o aumento da quantidade de itens.
- A seção permanece legível sem sobreposição ou corte em larguras de celular e desktop.
- Não há alteração nas informações das demais profissionais.

## Pendências para confirmação posterior

- Nome oficial completo da pós-graduação atualmente descrita como “Saúde Mental e Coletiva”.
- Nome oficial completo da pós-graduação atualmente descrita como “Educação Infantil”.
- Confirmação da Ana Elisa sobre o alcance exato das consultorias empresariais, especialmente se incluem diagnóstico organizacional, avaliação de riscos ou apenas formação e orientação.
- Confirmação sobre a terminologia preferida: “saúde do trabalhador”, “saúde no trabalho” ou uso combinado conforme o público.
