---
title: Habilidades
area: getting-started
summary: Guias que sua Machine segue. Crie os seus, importe do Claude ou do ChatGPT ou encontre um no ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: aa49a6397bc05fb4
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como "responder a perguntas sobre preços". Ela contém apenas instruções: não muda o que sua Machine tem permissão para fazer.

## Escreva uma habilidade

Em **Aprendizado**, **Habilidades**, toque em **Nova habilidade** ou **Começar de um exemplo**. Dê um **Nome**, diga **Quando usar** e escreva as **Instruções**. Depois, toque em **Salvar**.

## Quando uma habilidade é usada

Sua Machine aplica automaticamente a habilidade adequada a cada tarefa que prepara, sem você pedir: uma habilidade com o nome completo do quadro, projeto ou título da tarefa. As outras habilidades também aparecem junto, então uma voltada para esse tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também é aplicada.

## Executar uma habilidade por conta própria

Escolha **Executar quando…** em uma habilidade e diga o que deve iniciá-la, como "um cliente relata um bug". Você também pode definir uma frequência, como "toda segunda-feira às 9h". **Testar** abre a habilidade em [Rotinas](routines.md) e testa com base nas suas mensagens anteriores. Lá, **Teste na mais recente** aplica a habilidade a uma dessas mensagens e mostra o resultado. Nada é enviado nem salvo. Você também pode testar uma habilidade desativada.

**Adicionar** mantém a habilidade como uma rotina que sempre a segue. As rotinas só leem e preparam rascunhos: se uma habilidade terminar com o envio ou a publicação de algo, ela para em um rascunho para você.

Quando uma rotina é executada sozinha, o rascunho aparece como uma tarefa marcada **Da sua rotina**. Qualquer outro resultado aparece no cartão da rotina em Rotinas. Para interrompê-la, escolha **Pausar** ou **Parar** no menu ⋯ do cartão, ou desative a habilidade. Depois de duas tentativas sem sucesso, a rotina fica aguardando a habilidade. Ao reativá-la, essa espera é cancelada. Uma rotina que você pausou continua pausada.

## Usar uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Basta ter acesso de **Ler**.

Todas as fontes precisam estar dentro do escopo da conexão, inclusive as mensagens relacionadas que a preparação leu além das mensagens da própria tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você escreveu, precisa ter acesso aos dois.

Habilidades desativadas, aguardando aprovação, criadas a partir de notas ou baseadas em fontes privadas, ausentes ou não registradas ficam na sua Machine. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois que você as aprova.

## Importar

Toque em **Importar**:

- **Do Claude** ou **Do ChatGPT** e, depois, em **Encontrar minhas habilidades**. A busca é feita nessa conta, no navegador da sua Machine.
- Ou adicione uma habilidade por conta própria: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Selecione as habilidades que você quer e toque em **Importar selecionadas**. Só as instruções são importadas, nunca os scripts.

## Buscar no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma antes de instalar: elas são criadas por outras pessoas, não pela The Machine.

## A partir das suas notas

Quando muitas das suas notas falam sobre um tipo de tarefa, uma tarefa pode sugerir uma habilidade. Primeiro, ela verifica suas habilidades:

- Uma delas já faz esse trabalho: **Atualizar <skill>** mostra essa habilidade junto com o que as notas ensinam, destacando as mudanças. Só **Atualizar habilidade** altera a habilidade.
- Uma delas é relacionada, mas diferente: a tarefa explica como em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades que sua Machine sugere em Aprendizado > Habilidades passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa, e sua Machine a escreve ali. Abra **Ler a habilidade** e toque em **Criar habilidade** (ou em **Atualizar habilidade** se você já tiver uma). Nada é instalado antes disso. Se você a descartou em Aprendizado > Habilidades, a tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhar uma habilidade

Compartilhe uma habilidade com uma pessoa amiga ou colega de equipe. Ela pode ler e escolher se quer instalar. As edições posteriores só chegam até ela se você compartilhar de novo.
