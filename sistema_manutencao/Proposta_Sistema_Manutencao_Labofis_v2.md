# Proposta de desenvolvimento de um sistema de controle de manutenção para o Labofis

**Aplicação inicial: boia oceanográfica do laboratório**  
**Proponente:** José Mauro Xavier Elsas — engenheiro e graduando em Oceanografia na UERJ  
**Destinatário:** Professor Alexandre Fernandes — Labofis  
**Versão:** 2 — minuta para discussão  
**Data:** 27 de outubro de 2026

## 1. Apresentação

Propõe-se o desenvolvimento de um sistema de controle de manutenção adequado à estrutura e aos recursos do Labofis, tendo a boia oceanográfica do laboratório como aplicação inicial. O sistema deverá reunir informações sobre os equipamentos e seus componentes, organizar a manutenção preventiva e corretiva e relacionar as necessidades de serviços aos materiais, às compras e ao planejamento financeiro.

A proposta parte de uma necessidade prática: reduzir a ocorrência de indisponibilidades inesperadas e melhorar a preparação das intervenções, de forma compatível com a equipe e com os recursos financeiros do laboratório. Pretende-se desenvolver uma ferramenta de uso acessível, com possibilidade de implementação em Python, que possa ser mantida e ampliada ao longo do tempo.

Este documento apresenta o produto pretendido e os requisitos iniciais de seu desenvolvimento. Destina-se a subsidiar a elaboração, pelo professor responsável, de um projeto de pesquisa no qual o sistema constitua o resultado a ser desenvolvido e avaliado no âmbito da iniciação científica. A questão de pesquisa, o desenho metodológico e o cronograma acadêmico serão definidos nesse projeto.

## 2. Problema e justificativa

Conforme a experiência relatada no laboratório, há equipamentos que apresentam falhas de operação ou se encontram indisponíveis quando são necessários às atividades. Essa situação dificulta a programação dos trabalhos e pode exigir intervenções urgentes, compras imprevistas e reorganização das atividades.

A ausência de um controle integrado e de um plano de manutenção preventiva foi apontada como uma causa importante dessa situação. Essa avaliação inicial deverá ser examinada por meio do levantamento dos registros e das práticas existentes. Falhas também podem ter causas técnicas próprias, que precisam ser registradas e investigadas individualmente.

O controle proposto deverá permitir responder, de maneira simples, a questões como: o que precisa de manutenção, por qual motivo, em que prazo, com quais materiais, por quem e com qual previsão de custo. Deverá também preservar o histórico das intervenções e permitir verificar o que foi efetivamente executado.

A necessidade do Labofis é dispor de uma solução proporcional à sua capacidade de operação. O desenvolvimento deverá considerar o tempo disponível para alimentar o sistema, a facilidade de consulta, os custos de implantação e a continuidade de uso quando houver mudança de alunos ou de integrantes da equipe.

## 3. Objetivo do produto

Desenvolver e avaliar, em aplicação piloto na boia oceanográfica do Labofis, um sistema de controle de manutenção que integre programação de serviços, materiais, compras, planejamento financeiro e acompanhamento de desempenho, com possibilidade de expansão para outros equipamentos.

O sistema deverá permitir:

- Identificar a boia, seus conjuntos e os componentes incluídos no controle;
- Organizar tarefas preventivas a partir das recomendações dos fabricantes;
- Registrar falhas, intervenções corretivas, inspeções e serviços executados;
- Associar cada serviço aos materiais, documentos, responsáveis e recursos necessários;
- Antecipar necessidades de compras e de contratação de serviços;
- Apoiar a previsão do orçamento do ano seguinte;
- Produzir consultas, relatórios, gráficos e estatísticas úteis à gestão da manutenção.

## 4. Escopo inicial e possibilidade de expansão

A primeira aplicação ficará concentrada na boia oceanográfica e nos componentes selecionados com o laboratório. Essa delimitação permitirá organizar os dados, testar o fluxo de trabalho e avaliar o uso do sistema em um conjunto definido antes de ampliar sua abrangência.

O cadastro deverá representar a relação entre a boia e seus componentes, permitindo distinguir uma intervenção em um sensor de uma intervenção no conjunto completo. A relação de componentes, os limites da aplicação piloto e a identificação dos respectivos fabricantes e modelos serão confirmados no levantamento inicial.

O plano preventivo será baseado nos manuais e procedimentos aplicáveis a cada equipamento. Cada tarefa deverá indicar sua fonte, a revisão do documento e o critério que determina sua execução, como intervalo de calendário, tempo de operação ou condição observada, conforme a orientação pertinente. Recomendações ainda não localizadas ou não confirmadas deverão permanecer identificadas como pendências.

A estrutura dos cadastros e dos registros deverá permitir a inclusão futura de outros equipamentos. A expansão ocorrerá após a avaliação do piloto, preservando a simplicidade de uso.

## 5. Organização funcional proposta

Os módulos deverão compartilhar os mesmos cadastros e relacionar seus registros. Por exemplo, uma manutenção programada poderá gerar uma necessidade de material, que será atendida pelo estoque ou encaminhada para compra, com reflexo na previsão financeira.

| Módulo | Função principal | Informações e resultados esperados |
|---|---|---|
| Materiais | Controlar os materiais necessários às intervenções | Cadastro, especificação, unidade, localização, saldo, entradas, saídas e vinculação ao equipamento ou serviço; controle de validade e de número de série quando aplicável. |
| Programação de serviços | Organizar e acompanhar as manutenções preventivas e corretivas | Tarefas, procedimentos, periodicidades, datas previstas, responsáveis, prioridades, recursos necessários, situação e registro de execução. |
| Compras | Acompanhar o atendimento das necessidades de aquisição e contratação | Solicitação vinculada ao serviço ou à reposição de estoque, especificação, quantidade, cotações, prazo de fornecimento, situação e recebimento. |
| Financeiro | Apoiar o planejamento dos recursos de manutenção | Custos estimados, compromissos assumidos e gastos registrados, distribuídos por período e equipamento, com comparação entre previsto e realizado e previsão para o ano seguinte. |
| Controle de desempenho | Acompanhar a execução do plano e o comportamento dos equipamentos | Relatórios, gráficos e estatísticas de serviços, atrasos, falhas, indisponibilidade e custos, conforme a qualidade e a quantidade dos registros disponíveis. |

### 5.1. Materiais

O módulo de materiais deverá aproveitar, após avaliação, o trabalho já desenvolvido parcialmente. Será necessário verificar sua estrutura, os dados existentes e as adaptações necessárias para relacionar o consumo e a reserva de materiais aos serviços programados.

Além do saldo disponível, será útil distinguir quantidades já reservadas para intervenções e necessidades ainda sem atendimento. Os critérios de estoque mínimo e de reposição deverão ser definidos com o laboratório, considerando a importância do item, o consumo e o prazo de aquisição.

### 5.2. Programação de serviços

Cada serviço deverá ter um registro que permita acompanhar seu planejamento, sua execução e seu encerramento. Esse registro deverá reunir o equipamento, a tarefa, o procedimento aplicável, o prazo, o responsável, os recursos necessários e as evidências do que foi feito.

O encerramento deverá registrar a data efetiva, os materiais utilizados, os resultados, as pendências e a condição do equipamento após a intervenção. A programação seguinte deverá respeitar o critério de manutenção aplicável; um atraso não deverá alterar automaticamente o vencimento seguinte sem que esse critério seja considerado.

### 5.3. Compras

O acompanhamento das compras deverá tornar visível a relação entre o prazo de aquisição e a data em que o material ou serviço será necessário. O sistema deverá permitir identificar intervenções que dependam de itens ainda não disponíveis e acompanhar o atendimento de cada solicitação, inclusive quando o recebimento for parcial.

Os registros deverão se ajustar aos procedimentos administrativos utilizados pelo laboratório e pela universidade. A definição e a autorização das aquisições continuarão sob responsabilidade das instâncias competentes.

### 5.4. Financeiro

O planejamento financeiro deverá utilizar as intervenções previstas, as necessidades de reposição e as estimativas de contratação para compor a previsão de despesas do ano seguinte. Valores estimados deverão permanecer identificados e separados de compromissos e gastos efetivos, evitando dupla contagem.

A previsão poderá ser distribuída por mês e por categoria de despesa, com atualização conforme a programação e as condições de aquisição. O detalhamento deverá atender às necessidades de planejamento do laboratório e ser compatível com seus registros administrativos.

### 5.5. Controle de desempenho

Os primeiros indicadores deverão ser simples e calculáveis com os registros efetivamente disponíveis. Sugere-se avaliar inicialmente:

- Quantidade de serviços previstos, concluídos e vencidos;
- Proporção de serviços preventivos concluídos dentro do prazo;
- Ocorrências de falhas por componente e repetição de falhas;
- Tempo de indisponibilidade registrado;
- Custos previstos e realizados por período e equipamento;
- Pendências de manutenção decorrentes da falta de materiais ou serviços contratados.

Cada indicador deverá ter definição explícita, período de referência e regra de cálculo. A indisponibilidade deverá distinguir falhas de paradas programadas e de outras interrupções operacionais. Indicadores de confiabilidade mais elaborados poderão ser incorporados quando houver histórico suficiente, sem atribuir precisão indevida a séries curtas ou incompletas.

## 6. Fluxo de utilização

O funcionamento deverá acompanhar o ciclo de uma intervenção:

1. **Identificar a necessidade:** por vencimento de uma tarefa preventiva, inspeção ou ocorrência de falha.
2. **Planejar o serviço:** definir procedimento, prioridade, responsável, data, materiais e demais recursos.
3. **Verificar o atendimento dos recursos:** consultar o estoque, reservar materiais e registrar compras ou contratações necessárias.
4. **Acompanhar a execução:** atualizar a situação do serviço e registrar impedimentos ou alterações.
5. **Encerrar e atualizar:** registrar o que foi executado, materiais consumidos, custos, resultados e pendências, atualizando a programação conforme o procedimento aplicável.
6. **Avaliar o histórico:** utilizar os registros para acompanhar desempenho e revisar o planejamento com os responsáveis técnicos.

### 6.1. Diagrama do fluxo de manutenção

O diagrama mostra como uma necessidade de manutenção se transforma em serviço executado e em informação para o próximo planejamento. O plano preventivo deriva dos procedimentos dos fabricantes; falhas e inspeções também podem iniciar o fluxo.

```mermaid
flowchart TD
    A["Plano preventivo do fabricante"] --> C["Programar o serviço"]
    B["Falha ou inspeção"] --> C
    C --> D["Verificar materiais e recursos"]
    D --> E{"Recursos disponíveis?"}
    E -->|Sim| H["Reservar materiais e confirmar execução"]
    E -->|Não| F["Planejar recursos financeiros e autorizações"]
    F --> G["Comprar ou contratar e acompanhar atendimento"]
    G --> D
    H --> I["Executar e registrar o serviço"]
    I --> J["Atualizar histórico, estoque e custos"]
    J --> K["Avaliar desempenho e pendências"]
    K --> C
    C -.-> L["Prever orçamento do ano seguinte"]
    J -.-> L
    L -.-> F
```

**Figura 1 — Fluxo proposto para o controle de manutenção da boia.** As setas contínuas representam o ciclo operacional; as tracejadas indicam informações utilizadas no planejamento financeiro. A execução depende da confirmação dos recursos necessários e das autorizações aplicáveis.

Quando houver falta de material ou de serviço contratado, a necessidade seguirá para o planejamento financeiro e o acompanhamento de compras. O retorno à verificação permitirá conferir se o atendimento foi suficiente, inclusive nos recebimentos parciais. Outras pendências, como disponibilidade de pessoal ou condições de acesso à boia, serão tratadas na programação antes da execução.

O encerramento alimentará o histórico, o estoque, os custos e os indicadores. Essas informações apoiarão a programação seguinte e a atualização do orçamento, respeitando os critérios dos fabricantes e a avaliação dos responsáveis técnicos.

## 7. Diretrizes de desenvolvimento e uso

Python é a linguagem inicialmente considerada por sua acessibilidade ao proponente e pela possibilidade de desenvolver rotinas de cadastro, consulta, análise e geração de relatórios. A escolha da interface e do armazenamento de dados deverá ocorrer após o levantamento das condições de uso no laboratório.

São requisitos iniciais:

- Interface em português e campos com instruções claras;
- Identificadores únicos para equipamentos, componentes, materiais e serviços;
- Registro de responsável e data das operações relevantes;
- Validação de dados para reduzir inconsistências e duplicidades;
- Consulta ao histórico e acesso aos procedimentos associados;
- Exportação de dados e relatórios em formatos de uso corrente;
- Rotina de cópia de segurança e recuperação dos dados;
- Documentação suficiente para instalação, uso e continuidade do desenvolvimento;
- Definição de quem poderá cadastrar, alterar e encerrar registros, conforme a organização da equipe.

As exigências de preenchimento deverão se limitar às informações necessárias ao controle. A facilidade de uso e o esforço de atualização serão aspectos centrais da avaliação do piloto.

## 8. Etapas sugeridas para desenvolver o produto

As etapas abaixo constituem uma sequência inicial de trabalho, a ser ajustada pelo professor no projeto de pesquisa.

| Etapa | Atividade | Resultado esperado |
|---|---|---|
| Levantamento | Reunir documentação da boia, registros existentes, necessidades dos usuários e módulo de materiais já desenvolvido | Relação de requisitos, componentes e fontes documentais, com lacunas identificadas. |
| Organização da manutenção | Cadastrar equipamentos e estruturar tarefas a partir dos procedimentos dos fabricantes | Plano preventivo inicial e modelos de registro de falhas e serviços. |
| Desenvolvimento do núcleo | Implementar cadastro, materiais e programação de serviços | Protótipo capaz de acompanhar uma intervenção e seu consumo de materiais. |
| Integração | Incorporar compras, planejamento financeiro e relatórios | Fluxo integrado entre necessidades, recursos e execução. |
| Aplicação piloto | Utilizar o sistema nas atividades selecionadas da boia | Registros de uso, dificuldades, inconsistências e oportunidades de melhoria. |
| Avaliação e documentação | Verificar os resultados e consolidar os ajustes | Versão avaliada, documentação e recomendações para continuidade e expansão. |

## 9. Resultados esperados e avaliação

Espera-se obter um sistema funcional aplicado à boia, acompanhado de cadastros organizados, plano preventivo documentado, histórico das intervenções registradas e instrumentos de planejamento de serviços, materiais e despesas.

A avaliação deverá verificar se o sistema permite localizar informações, identificar vencimentos e pendências, relacionar serviços aos recursos necessários e recuperar o histórico de maneira consistente. Também deverá considerar a compreensão dos usuários e o tempo necessário para manter os registros atualizados.

Os benefícios esperados incluem maior previsibilidade das intervenções, melhor preparação das compras e preservação do conhecimento sobre os equipamentos. Uma eventual redução de falhas, custos ou indisponibilidade dependerá da execução das ações de manutenção e da existência de dados comparáveis durante um período adequado. Esses resultados deverão ser medidos quando as condições do piloto permitirem.

## 10. Informações a reunir para o detalhamento

Para transformar a proposta em requisitos de implementação, será necessário reunir:

- Manuais e procedimentos da boia e dos componentes incluídos no piloto;
- Relação dos equipamentos, fabricantes, modelos e identificações disponíveis;
- Registros existentes de falhas, manutenções, materiais e despesas;
- Arquivos e descrição do módulo de materiais já desenvolvido;
- Forma atual de solicitar compras, contratar serviços e acompanhar recursos;
- Identificação dos usuários e responsáveis pela atualização dos registros;
- Condições de instalação, acesso, armazenamento e cópia de segurança;
- Prioridades e critérios de avaliação acordados com o professor e a equipe.

Essas informações serão levantadas na etapa inicial e permitirão ajustar o nível de detalhamento do sistema à realidade do laboratório.

## 11. Encaminhamento

Propõe-se discutir com o Professor Alexandre Fernandes a adequação deste escopo e sua utilização como base para um projeto de iniciação científica. A aplicação inicial na boia permitirá desenvolver e avaliar o produto em uma situação concreta, preservando a possibilidade de ampliação posterior para outros equipamentos do Labofis.
