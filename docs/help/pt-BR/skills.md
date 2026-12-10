---
title: Habilidades
area: settings
summary: Guias que sua Machine segue. Crie os seus, importe do Claude ou do ChatGPT ou encontre um no ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 20150e81b7e700f7
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como "responder a perguntas sobre preços". Ela contém apenas instruções: nunca muda o que sua Machine tem permissão para fazer.

## Crie uma habilidade

Em **Configurações**, **Habilidades**, toque em **Nova habilidade** ou **Começar de um exemplo**. Dê um **Nome**, preencha **Quando usar** e **Instruções** e toque em **Salvar**.

## Quando uma habilidade é usada

Cada tarefa que sua Machine prepara recebe a habilidade mais adequada, sem você precisar pedir: uma com o nome completo do quadro, projeto ou título. Suas outras habilidades também aparecem junto dela. Assim, uma habilidade para aquele tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também é seguida.

## Use uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem exibi-las como comandos de barra. O acesso de **Ler** é suficiente.

Todas as fontes precisam estar dentro do escopo da conexão, inclusive as mensagens relacionadas que a preparação leu além das mensagens da própria tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você criou diretamente em Configurações, precisa de acesso aos dois.

Habilidades desativadas, aguardando aprovação, criadas a partir de notas ou baseadas em fontes privadas, ausentes ou não registradas ficam na sua Machine. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois de você aprová-las.

## Importe habilidades

Toque em **Importar**:

- **Do Claude** ou **Do ChatGPT** e, em seguida, **Encontrar minhas habilidades**. A busca é feita nessa conta, no navegador da sua Machine.
- Ou importe uma habilidade: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Selecione as habilidades que quiser e toque em **Importar selecionadas**. Só as instruções são importadas, nunca os scripts.

## Pesquise no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma antes de instalar: elas são criadas por outras pessoas, não pela The Machine.

## A partir das suas notas

Quando muitas das suas notas tratam do mesmo tipo de tarefa, uma tarefa sugere uma habilidade. Primeiro, ela verifica suas habilidades:

- Uma habilidade já faz esse trabalho: **Atualizar <skill>** mostra essa habilidade junto com o que as notas ensinam, com as alterações destacadas. Só **Atualizar habilidade** modifica a habilidade.
- Uma habilidade tem relação com o assunto, mas é diferente: a tarefa explica como em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades que sua Machine sugere em **Configurações > Habilidades** passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa e sua Machine a escreverá ali. Abra **Ler a habilidade** e toque em **Criar habilidade** (ou em **Atualizar habilidade** para uma que você já tem). Nada é instalado antes disso. Se você a descartou em **Configurações > Habilidades**, a tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhe uma habilidade

Compartilhe uma habilidade com uma pessoa amiga ou colega de equipe. Ela poderá ler e decidir se quer instalar. Se você fizer alterações depois, só receberá a versão atualizada se compartilhar de novo.
