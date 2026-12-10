---
title: Conhecimento para outra IA
area: settings
summary: Leve o que sua Machine aprendeu para qualquer outra IA, em arquivos simples que qualquer IA consegue ler.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9c09055d277692e6
---
Tudo o que sua Machine aprende pertence a você. Compartilhe com outra IA, como ChatGPT ou Claude, ou guarde para você.

## Exporte

1. Em **Configurações** › **Geral** › **Exportar**, selecione **Exportar** ao lado de **Conhecimento para outra IA**.
2. Por padrão, **Texto das mensagens** fica desativado: o arquivo inclui apenas de onde veio cada item e quando. Ative essa opção para incluir o texto.
3. Ative **Privado e Cuidadoso** somente se quiser incluir projetos só seus, conversas privadas e Fleets Cuidadosos.
4. Se quiser, defina uma **Frase secreta** (com pelo menos 10 caracteres) para criptografar o arquivo.
5. Selecione **Baixar**. O arquivo só pode ser baixado uma vez.

Funciona da mesma forma em uma Machine hospedada e no seu próprio computador.

## O que vem no arquivo

- Pessoas, organizações e projetos: uma página Markdown para cada um, com as relações entre eles.
- Fatos e preferências: o que sua Machine sabe sobre você e sobre eles.
- Fatos antigos: o que não é mais válido (porque terminou ou foi substituído) e o que entrou no lugar. Fatos que você removeu ficam de fora.
- Regras, seu jeito de escrever e assinaturas: o que orienta seus rascunhos.
- Habilidades: seus guias práticos, estejam ativados ou não.
- Contexto: briefings da equipe, linhas de resumo, promessas e tarefas em aberto.
- O que aconteceu: tarefas encerradas, o que sua Machine propôs, o que você alterou e decidiu, o que foi enviado e quais foram os resultados. O texto das mensagens só é incluído se você ativar essa opção.
- Fontes: de onde veio cada item, com o ID e a data, e quando uma mensagem foi alterada depois de ser lida. Se uma mensagem for excluída da fonte original, ficam apenas o ID e a data de envio. Mensagens que você excluiu e pessoas que você apagou ficam totalmente de fora.
- Como foi criado: qual modelo de IA e qual versão da sua Machine escreveu cada item, além das instruções usadas como ponto de partida.

Contatos e tarefas também vêm em planilhas (CSV). Um README no início explica à IA como ler tudo. Envie o arquivo zip à IA como arquivo de conhecimento ou projeto.

## O que fica de fora

Senhas, chaves e dados de acesso nunca são incluídos. Os dados, as configurações e as fotos de colegas de equipe também ficam de fora. Para transferir sua Machine inteira, consulte [Transferir para outro computador](moving.md).

Para desenvolvedores: [o formato do arquivo](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
