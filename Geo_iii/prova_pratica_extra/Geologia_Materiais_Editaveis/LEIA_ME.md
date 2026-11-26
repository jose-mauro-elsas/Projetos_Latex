# Geologia III - materiais com comparação visual

Material prático: edição visual de 22 de outubro de 2026. Material teórico: revisão consolidada de 23 de outubro de 2026, com processos, produtos e evidências, águas profundas detalhadas e icnofósseis. José Mauro Xavier Elsas.

## Arquivos

- `Geologia_Manual_Pratico.md`: texto do manual de consulta, com fotografias e esquemas à esquerda e critérios de reconhecimento à direita.
- `Geologia_Guia_Teorico.md`: ambientes sedimentares, processos, fácies e esquemas próximos do texto.
- `figuras/`: esquemas usados nos dois guias; manter junto dos arquivos Markdown.
- `fotos_usp/`: 20 fotos do IGc-USP, legendas, créditos e catálogo offline.
- `baixar_imagens_geologia.py`: script para consultar a galeria e baixar novamente as fotos, se necessário.

As imagens já estão incluídas neste pacote. Não é necessário executar o script para ler os materiais. Extraia o ZIP inteiro antes de abrir os arquivos. No VS Code, abra o Markdown e use `Ctrl+Shift+V` para o preview. As pranchas comparativas usam tabelas HTML para manter imagem e descrição lado a lado.

## Ver todas as fotos

Abra `fotos_usp/catalogo_visual.html` em seu navegador. As fotos funcionam offline; os links das fontes precisam de internet. Os arquivos JSON e CSV guardam os endereços originais, as legendas, os créditos e os resultados dos downloads.

## Executar o script no Windows

Requer Python 3.10 ou mais recente. Usa apenas a biblioteca padrão; não instala pacotes.

Abra um terminal na pasta extraída e execute:

```powershell
python .\baixar_imagens_geologia.py
```

Para apenas listar as imagens, sem baixá-las:

```powershell
python .\baixar_imagens_geologia.py --listar
```

Para selecionar temas ou escolher outra pasta:

```powershell
python .\baixar_imagens_geologia.py --temas "arenito,calcário,coquina" --destino "D:\Geologia\fotos_usp"
```

O programa reaproveita arquivos já existentes, registra erros no catálogo e encerra com código diferente de zero se um download falhar. Se a galeria mudar de estrutura, ele avisa que não encontrou figuras, em vez de inventar endereços ou substituir o conteúdo.

## Origem e créditos

Galeria: https://didatico.igc.usp.br/rochas/sedimentares/

Direitos: https://didatico.igc.usp.br/direitos-autorais/

Fotografias de rochas: **Larissa Garbelini e Philippe Luiz Lima Moreira Pinto / Seção de Materiais Didáticos do IGc-USP**. O site autoriza uso didático não comercial, com créditos à Seção e aos autores. As fotos foram mantidas com suas réguas e marcas originais. Os comentários de reconhecimento são explicações desenvolvidas para estes guias; nomes e códigos das amostras correspondem às legendas do acervo.

Os esquemas comparativos e de ambientes foram produzidos para o material. O prisma e o diagrama de Hjulström foram recuperados das notas anteriormente enviadas. Esses desenhos não são fotografias nem padrões calibrados para estimar percentuais.

## Usar na prova

Compare a característica descrita ao lado da imagem: contorno de grãos, seleção, suporte, material intergranular e estruturas. Evite decidir apenas pela cor ou pela semelhança geral da amostra. Confronte depois com os diagramas e convenções usados pelo professor. As fotos externas de algumas rochas não permitem resolver toda a mineralogia ou a textura interna; o guia identifica essas limitações.


## Evitar titulos isolados no PDF exportado pelo VS Code

1. Mantenha impressao_geologia.css na mesma pasta do arquivo Markdown.
2. Abra Preferences: Open User Settings (JSON) no VS Code (Ctrl+Shift+P).
3. Acrescente as duas propriedades de configuracao_markdown_pdf.json ao settings.json existente. Preserve as demais configuracoes; se markdown-pdf.styles ja existir, adicione o CSS a essa lista.
4. Exporte o PDF novamente com a extensao Markdown PDF. A mudanca e aplicada durante uma nova exportacao; um PDF anterior nao e alterado automaticamente.

O CSS mantem titulos com o bloco seguinte, controla viuvas/orfas e evita separar figuras de suas legendas. A extensao precisa carregar esse arquivo: apenas deixa-lo na pasta nao ativa as regras. O PDF enviado em 24/10 foi examinado para identificar o problema; a aplicacao no seu conversor sera verificada na nova exportacao.
