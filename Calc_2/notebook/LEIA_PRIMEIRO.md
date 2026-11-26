# Cálculo II — leia primeiro

**Atualizado em 28/10/2026.** Há **25 notebooks preparados**, organizados em unidades curtas. O percurso principal chega a integrais duplas e coordenadas polares; há conteúdos de apoio e trechos das fontes ainda pendentes.

**Quem resolve os exercícios sou eu.** As confirmações de recebimento dos arquivos não são um registro de exercícios resolvidos ou de assuntos dominados. Meu progresso será preenchido por mim.

## 1. Como usar o material

1. Escolho uma unidade e confiro seus pré-requisitos.
2. Leio a teoria e faço as previsões pedidas antes de executar as demonstrações.
3. Resolvo as atividades no papel ou nas células de texto, registrando minhas tentativas.
4. Uso Python para aprender o recurso apresentado e conferir etapas depois da tentativa.
5. Registro onde parei, o que entendi e a dúvida que quero discutir.

As soluções completas e os gabaritos só serão acrescentados quando eu solicitar. A ajuda pode começar por uma pergunta orientadora ou uma pista gradual.

Mantenho tentativas e correções úteis, em vez de apagar todo o desenvolvimento anterior. Ao enviar complementos, identifico a unidade e a página ou exercício correspondente; não é necessário reenviar conteúdo repetido.

## 2. Índice dos notebooks preparados

Os links abaixo são relativos: funcionam com este arquivo e os notebooks na **mesma pasta**, mantendo os nomes. As letras B e C indicam continuações; leio a unidade principal antes delas. Nos blocos 03 e 12, a regra da cadeia aparece em contextos diferentes: primeiro ligada ao TFC de uma variável; depois em composições de várias variáveis.

A coluna **Meu estudo** fica sem preenchimento automático. Posso usar: *a iniciar*, *em estudo*, *com dúvidas* ou *revisado por mim*, acrescentando a data. “Revisado” não significa que todas as questões tenham sido esgotadas.

| Unidade | Notebook | Meu estudo |
|---|---|---|
| 01 | [Área sob uma curva](01_area_sob_uma_curva.ipynb) | — |
| 02 | [Somas de Riemann e integrabilidade](02_somas_de_riemann.ipynb) | — |
| 03 | [Teorema Fundamental do Cálculo](03_teorema_fundamental_do_calculo.ipynb) | — |
| 03B | [TFC: limites variáveis e regra da cadeia](03B_limites_variaveis_e_regra_da_cadeia.ipynb) | — |
| 04 | [Área entre curvas](04_area_entre_curvas.ipynb) | — |
| 04B | [Tiras horizontais e prática de áreas](04B_tiras_horizontais_e_pratica_de_areas.ipynb) | — |
| 05 | [Volumes de sólidos de revolução](05_volumes_discos_e_aneis.ipynb) | — |
| 05B | [Cascas cilíndricas e comparação entre métodos](05B_cascas_cilindricas_e_comparacao.ipynb) | — |
| 06 | [Comprimento de arco](06_comprimento_de_arco.ipynb) | — |
| 07 | [Integrais impróprias: definição e convergência](07_integrais_improprias.ipynb) | — |
| 07B | [Integrais de potências e testes de comparação](07B_potencias_e_testes_de_comparacao.ipynb) | — |
| 08 | [Funções de várias variáveis: domínio e representação](08_funcoes_de_varias_variaveis.ipynb) | — |
| 08B | [Cortes e superfícies quádricas](08B_cortes_e_superficies_quadricas.ipynb) | — |
| 08C | [Limites e continuidade de várias variáveis](08C_limites_e_continuidade.ipynb) | — |
| 09 | [Derivadas parciais e interpretação geométrica](09_derivadas_parciais.ipynb) | — |
| 10 | [Curvas de nível e introdução ao gradiente](10_curvas_de_nivel_e_gradiente.ipynb) | — |
| 10B | [Derivadas direcionais e direção de maior crescimento](10B_derivadas_direcionais.ipynb) | — |
| 11 | [Diferenciabilidade, plano tangente e aproximação linear](11_diferenciabilidade_e_plano_tangente.ipynb) | — |
| 12 | [Regra da cadeia em várias variáveis](12_regra_da_cadeia.ipynb) | — |
| 12B | [Derivadas de ordem superior e derivadas mistas](12B_derivadas_de_ordem_superior.ipynb) | — |
| 13 | [Extremos de funções de duas variáveis](13_extremos_de_duas_variaveis.ipynb) | — |
| 13B | [Otimização com restrição e multiplicadores de Lagrange](13B_multiplicadores_de_lagrange.ipynb) | — |
| 14 | [Integrais duplas em retângulos e integrais iteradas](14_integrais_duplas_em_retangulos.ipynb) | — |
| 14B | [Regiões gerais e mudança da ordem de integração](14B_regioes_e_mudanca_de_ordem.ipynb) | — |
| 14C | [Coordenadas polares e elemento de área](14C_coordenadas_polares.ipynb) | — |

Os arquivos foram preparados para leitura e modificação, com atividades em aberto. As notas de origem de cada unidade distinguem conteúdo retomado das fontes e complementos novos. A existência do arquivo não certifica ausência de erros matemáticos.

## 3. Correspondência com a ementa fornecida

| Bloco da ementa | Unidades preparadas |
|---|---|
| Integral definida, Riemann e TFC | 01, 02, 03 e 03B |
| Áreas e volumes de revolução | 04, 04B, 05 e 05B |
| Comprimento de arco e integrais impróprias | 06, 07 e 07B |
| Funções de várias variáveis, limites e continuidade | 08, 08B e 08C |
| Parciais, níveis, gradiente e direcionais | 09, 10 e 10B |
| Plano tangente, diferencial e regra da cadeia | 11 e 12 |
| Derivadas de ordem superior | 12B |
| Extremos e Lagrange | 13 e 13B |
| Integrais duplas, área e polares | 14, 14B e 14C |

A referência é `Ementa_Calc_II.tex`, do pacote de fontes. O título amplo “Integrais Múltiplas” foi desenvolvido nesta etapa como integrais duplas; integrais triplas não têm uma unidade própria. Também não há, nesta organização, unidades próprias de integrais de linha ou de superfície. Sua inclusão depende do conteúdo efetivamente exigido na disciplina, sem presumir que estejam no programa apenas pelo nome “Cálculo II”.

Funções com três entradas foram introduzidas conceitualmente, mas a maior parte das atividades práticas de cálculo diferencial usa duas variáveis. Se o curso cobrar desenvolvimento adicional em três variáveis, esse será um complemento a organizar.

## 4. Pendências reais

### Conteúdos de apoio ainda sem unidade própria

| Prioridade | Pendência | Fonte e encaminhamento |
|---|---|---|
| 1 | **Integração por substituição** | Parte final de `Calculo_de_area_sob_uma_curva.tex` e exemplo de prova em `Teorema_Fundamental_do_Calculo.tex`. Preparar uma unidade curta sobre escolha da substituição, fatores constantes, domínio e mudança dos limites, com exercícios em aberto. |
| 2 | **Consulta de identidades trigonométricas** | `relacoes_trigonogetricas.tex` e o PDF preservado no pacote. Produzir uma referência curta em Markdown, revisando condições de validade e notação compatível com o editor. |

A unidade de substituição tem prioridade porque o recurso já aparece em atividades do percurso. O exercício de prova reservado na fonte é a integral de seno de ângulo duplo multiplicado por uma exponencial composta em seno ao quadrado, no intervalo original de 0 a π/6. Seu enunciado deve ser preservado; os limites transformados e as avaliações antigas precisam ser refeitos durante o estudo, sem usar a solução da fonte como gabarito.

### Trechos que precisam de identificação ou decisão

| Trecho | Situação e próximo cuidado |
|---|---|
| Região por trechos no final do arquivo do TFC | Continua reservada. Usa curvas também presentes em outro problema, mas acrescenta o eixo como fronteira e descreve outra região. Reconstruir o enunciado e o desenho antes de incorporar. |
| Imagem associada a reta e raiz | Identificação incerta nas fontes e nos scripts. Não inferir a equação apenas pelo nome da imagem. |
| Exercício sobre peso, calorias e atividade física | Enunciado incompleto em `Interpretacao_Geometrica.tex`. Só incorporar se houver complemento que esclareça a pergunta. |
| Hélice e superfície helicoidal | A fonte precisa distinguir raio fixo, que dá uma curva, de dois parâmetros independentes para uma superfície. É um complemento possível, não uma quádrica da 08B. |
| Polígonos inscritos e aproximação do disco | Permanece nas fontes como complemento opcional à unidade 02. |
| Função de Thomae, chamada “pipoca” | Citada na fonte do TFC, sem atividade própria nos notebooks atuais. Rever se for relevante ao aprofundamento em integrabilidade. |

As anotações manuscritas podem resolver lacunas específicas. Elas serão incorporadas por assunto, sem necessidade de transcrever o caderno inteiro antes de estudar.

### Revisão que continua nas fontes

Os notebooks corrigem ou reorganizam passagens usadas em cada unidade, mas os arquivos `.tex`, os PDFs e os scripts antigos não foram integralmente atualizados por essas mudanças. Ainda há acentuação corrompida, repetições, erros em contas e divergências entre curvas, intervalos e legendas nas fontes.

As notas de origem dos notebooks registram as decisões já tomadas. Uma futura apresentação em LaTeX deve partir do conteúdo revisado durante o estudo, sem voltar a importar automaticamente as contas antigas.

## 5. Reservas antigas que já foram incorporadas

Esta tabela evita tratar como pendência algo que apenas continua mencionado como “reservado” em uma unidade anterior.

| Reserva nas etapas anteriores | Onde entrou |
|---|---|
| Três exercícios de áreas separados na unidade 04 | 04B |
| Integrais impróprias mencionadas no arquivo do TFC | 07 e 07B |
| Classificação das superfícies e limites de várias variáveis | 08B e 08C |
| Exercício 5 da segunda lista: cortes, tangentes e plano | 11, atividade 1 |
| Expressão com produto e quociente `xy(x²−y²)/(x²+y²)` | 12B, atividades 2 e 3; a extensão à origem foi explicitada como complemento novo |
| Regra da cadeia que abre a interpretação geométrica | 12, com hipóteses explícitas |
| Três exercícios de otimização condicionada | 13B |

“Incorporado” descreve a presença e a organização do conteúdo. Não significa exercício resolvido por mim.

## 6. Formatos e organização dos arquivos

| Formato | Papel |
|---|---|
| `.md` | Índice, consultas curtas e registros de estudo |
| `.ipynb` | Teoria, minhas tentativas e experiências com Python |
| `.tex` e PDF | Fontes preservadas e futura apresentação final revisada |
| Fotos de anotações | Complementos ligados a uma unidade ou dúvida concreta |

Para executar os laboratórios, o ambiente Python precisa das bibliotecas usadas em cada unidade: **NumPy, Matplotlib e SymPy**. Seleciono o ambiente correspondente no editor e executo as células de cima para baixo. As figuras incorporadas ajudam na leitura, mas modificações no código só aparecem depois da execução.

Não é necessário aprender bibliotecas inteiras de uma vez. Cada comando entra no contexto de uma tarefa matemática. Gráfico, conferência simbólica, aproximação numérica e demonstração têm papéis diferentes.

O pacote `Calculo_II_organizado.zip` foi uma triagem das fontes anterior à criação dos notebooks. **Ele não é um pacote atualizado com os 25 notebooks.** As pastas abaixo pertencem ao conteúdo extraído desse ZIP:

| Pasta ou arquivo do pacote | Conteúdo |
|---|---|
| `fontes_latex/` | Textos, imagens e configurações; documento principal `Caderno_de_Calc_II.tex` |
| `python_originais/` | Scripts antigos, sujeitos à revisão de curvas, intervalos e legendas |
| `referencias_pdf/` | PDFs preservados para consulta |
| `figuras_compiladas/` | Gráficos externalizados em PDF |
| `ferramentas_antigas/` | Scripts de manutenção anteriores |
| `historico/` | Versões e pacotes antigos preservados para comparação |
| `inventario.tsv` | Registro da triagem e dos arquivos omitidos da cópia organizada |

O `LEIA_PRIMEIRO.md` contido naquele ZIP registra a etapa inicial. Este arquivo separado é o índice atualizado. Os notebooks podem ficar junto dele; o pacote de fontes pode permanecer em uma subpasta própria.

O original enviado foi preservado. Na triagem, saíram da cópia organizada auxiliares de compilação, caches e temporários; versões antigas com conteúdo foram mantidas para comparação. Não é necessário reintroduzir auxiliares de compilação nos notebooks.

## 7. Registro de estudo

Posso copiar este modelo para uma unidade ou exercício:

- **Unidade e atividade:**
- **Data:**
- **Minha tentativa:**
- **Onde parei:**
- **Dúvida ou ajuda solicitada:**
- **Conferência feita depois da tentativa:**
- **Correção e motivo:**
- **O que aprendi:**
- **O que quero revisar depois:**

Meu estado de estudo é independente do estado de revisão do arquivo. Uma unidade pode estar preparada, ter uma dúvida matemática a revisar e ainda conter exercícios que não comecei.

## 8. Próxima sequência de trabalho

1. Preparar o apoio de **integração por substituição**, aproveitando o que ficou reservado.
2. Organizar a consulta curta de identidades trigonométricas.
3. Trabalhar as unidades e acrescentar dúvidas, correções e tentativas reais.
4. Incorporar fotos ou listas apenas quando acrescentarem algo ou esclarecerem uma pendência.
5. Reavaliar a cobertura com as exigências e listas da disciplina; preparar o LaTeX final depois da revisão do conteúdo.

## 9. Registro desta atualização

O índice inicial foi substituído por uma lista dos **25 notebooks existentes**, com nomes e links conferidos. A correspondência com a ementa foi explicitada; pendências abertas foram separadas das reservas já incorporadas. Nenhuma atividade foi marcada como resolvida ou dominada, e nenhum gabarito foi acrescentado.
