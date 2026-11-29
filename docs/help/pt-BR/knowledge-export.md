---
title: Conhecimento para outra IA
area: settings
summary: Leve o que sua Machine aprendeu para qualquer outra IA, em arquivos simples que qualquer IA consegue ler.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
Tudo o que sua Machine aprende pertence a você. Compartilhe com outra IA, como ChatGPT ou Claude, ou guarde para você.

## Exporte

1. Em **Configurações** › **Geral** › **Exportar**, clique em **Exportar** ao lado de **Conhecimento para outra IA**.
2. **Texto das mensagens** vem desativado por padrão: o arquivo inclui apenas a origem de cada informação e quando ela foi registrada. Ative essa opção para incluir o texto.
3. Ative **Privado e Cuidadoso** somente se quiser incluir projetos visíveis só para você, conversas privadas e Fleets Cuidadosos.
4. Se quiser, defina uma **Frase secreta** (com pelo menos 10 caracteres) para criptografar o arquivo.
5. Clique em **Baixar**. O arquivo só pode ser baixado uma vez.

O processo é o mesmo em uma Machine hospedada e no seu próprio computador.

## O que vem no arquivo

- Pessoas, organizações e projetos: uma página Markdown para cada um, com as relações entre eles.
- Fatos e preferências: o que sua Machine sabe sobre você e sobre cada um deles.
- Fatos antigos: o que deixou de valer (porque terminou ou foi substituído) e o que entrou no lugar. Fatos que você removeu não são incluídos.
- Regras, seu jeito de escrever e assinaturas: o que orienta seus rascunhos.
- Habilidades: seus guias práticos, ativados ou não.
- Contexto: resumos da equipe, linhas de resumo, promessas e tarefas em aberto.
- O que aconteceu: tarefas concluídas, o que sua Machine propôs, o que você alterou e decidiu, o que foi enviado e o resultado. O texto das mensagens só é incluído se você ativar essa opção.
- Fontes: a origem de cada informação, com ID e data.

Os contatos e as tarefas também são incluídos em planilhas (CSV). No início, há um README que explica à IA como ler tudo. Envie o arquivo zip para a IA como arquivo de conhecimento ou projeto.

## O que fica de fora

Senhas, chaves e dados de acesso nunca são incluídos. Os dados, as configurações e as fotos dos colegas de equipe também ficam de fora. Para transferir sua Machine inteira, consulte [Mudar para outro computador](moving.md).

Para desenvolvedores: [formato do arquivo](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
