---
title: Habilidades
area: getting-started
summary: Instruções que sua Machine segue. Crie as suas, importe do Claude ou do ChatGPT ou encontre uma no ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: 7b057a259adbf84c
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como "responder a perguntas sobre preços". Ela contém apenas instruções: nunca muda o que sua Machine tem permissão para fazer.

## Crie uma habilidade

Em **Aprendizado**, **Habilidades**, toque em **Nova habilidade** ou **Começar de um exemplo**. Dê um **Nome**, diga **Quando usar** e escreva as **Instruções**. Depois, toque em **Salvar**.

## Quando uma habilidade é usada

Cada tarefa que sua Machine prepara recebe a habilidade adequada, sem você pedir: uma habilidade com o nome igual ao do quadro, projeto ou título, por extenso. Suas outras habilidades também são listadas junto dela, então uma voltada para esse tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também é seguida.

## Execute uma habilidade por conta própria

Escolha **Executar quando…** em uma habilidade e diga o que a inicia, como "um cliente relata um bug". Você também pode definir uma frequência, como "toda segunda-feira às 9h". **Testar** abre a habilidade em [Rotinas](routines.md) e a testa com suas mensagens anteriores. Lá, **Teste na mais recente** aplica a habilidade a uma dessas mensagens e mostra o resultado. Nada é enviado nem salvo. Você também pode testar uma habilidade desativada.

**Adicionar** mantém a habilidade como uma rotina que sempre a segue. As rotinas apenas leem e preparam rascunhos: se uma habilidade termina em envio ou publicação, ela para em um rascunho para você.

Quando é executada por conta própria, a habilidade gera um rascunho como tarefa, marcado como **Da sua rotina**. Qualquer outro resultado aparece no cartão da rotina em Rotinas. Para interrompê-la, escolha **Pausar** ou **Parar** no menu ⋯ do cartão, ou desative a habilidade.

## Use uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps com suporte a prompts do MCP também podem mostrá-las como comandos de barra. O acesso **Ler** é suficiente.

Todas as fontes precisam estar dentro do escopo da conexão, inclusive mensagens relacionadas que a preparação leu além das mensagens da própria tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você mesmo criou, precisa de acesso a ambos.

Habilidades desativadas, aguardando aprovação, criadas a partir de notas ou baseadas em fontes privadas, ausentes ou não registradas permanecem na sua Machine. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois de você aprová-las.

## Importe habilidades

Toque em **Importar**:

- **Do Claude** ou **Do ChatGPT** e, depois, em **Encontrar minhas habilidades**. A busca é feita nessa conta, no navegador da sua Machine.
- Ou adicione uma habilidade: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Escolha as habilidades que quiser e toque em **Importar selecionadas**. Só as instruções são importadas, nunca os scripts.

## Pesquise no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma antes de instalá-la: elas são criadas por outras pessoas, não pela The Machine.

## A partir das suas notas

Quando muitas das suas notas tratam de um mesmo tipo de tarefa, uma tarefa sugere uma habilidade. Primeiro, ela verifica suas habilidades:

- Uma habilidade já faz esse trabalho: **Atualizar <skill>** mostra a habilidade com o que as notas ensinam e destaca as alterações. Só **Atualizar habilidade** faz a mudança.
- Uma habilidade é relacionada, mas diferente: a tarefa explica como em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades que sua Machine sugere em Aprendizado > Habilidades passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa, e sua Machine a escreve ali mesmo. Abra **Ler a habilidade** e toque em **Criar habilidade** (ou em **Atualizar habilidade**, se você já tiver uma). Nada é instalado antes disso. Descartou a habilidade em Aprendizado > Habilidades? A tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhe uma habilidade

Compartilhe uma habilidade com uma amizade ou colega de equipe. A pessoa pode ler e decidir se quer instalá-la. As edições futuras só chegam até ela se você compartilhar de novo.
