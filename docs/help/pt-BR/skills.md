---
title: Habilidades
area: getting-started
summary: Guias que sua Machine segue. Crie as suas, importe do Claude ou do ChatGPT ou encontre uma no ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: d166c1f34fb0baf5
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como “responder a perguntas sobre preços”. Ela contém apenas instruções: nunca muda o que sua Machine tem permissão para fazer.

## Criar uma habilidade

Em **Aprendizado**, **Habilidades**, pressione **Nova habilidade** ou **Começar de um exemplo**. Dê um **Nome**, diga **Quando usar** e escreva as **Instruções**. Depois, pressione **Salvar**.

## Quando uma habilidade é usada

Sua Machine associa automaticamente a habilidade adequada a cada tarefa que prepara, sem você precisar pedir. Ela escolhe uma habilidade com o nome completo do quadro, projeto ou título da tarefa. As outras habilidades também aparecem junto, então uma que se aplique àquele tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também é seguida.

## Executar uma habilidade por conta própria

Escolha **Executar quando…** em uma habilidade e diga o que dá início a ela, como “um cliente relata um bug”. Você também pode definir uma frequência, como “toda segunda-feira às 9h”. **Testar** abre a habilidade em [Rotinas](routines.md) e a testa com mensagens anteriores suas. Lá, **Teste na mais recente** aplica a habilidade a uma dessas mensagens e mostra o resultado. Nada é enviado nem salvo. Você também pode testar uma habilidade desativada.

**Adicionar** mantém a habilidade como uma rotina que sempre a segue. As rotinas só leem e preparam rascunhos. Se uma habilidade terminar com o envio ou a publicação de algo, a rotina para no rascunho para você.

Quando é executado por conta própria, um rascunho aparece como uma tarefa marcada **Da sua rotina**. Qualquer outro resultado aparece no cartão da rotina em Routines. Para interromper a rotina, escolha **Pausar** ou **Parar** no menu ⋯ do cartão, ou desative a habilidade. Depois de duas execuções com falha, a rotina aguarda a habilidade. Ativar a habilidade novamente encerra essa espera. Uma rotina que você pausou continua pausada.

## Usar uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. Basta ter acesso de **Ler**.

Todas as fontes precisam estar dentro do escopo da conexão, inclusive mensagens relacionadas que foram lidas durante a preparação, além das próprias mensagens da tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você criou, precisa ter acesso a ambos.

Habilidades desativadas, aguardando aprovação, criadas com base em notas ou baseadas em fontes privadas, ausentes ou não registradas ficam na sua Machine. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois que você as aprova.

## Importar

Pressione **Importar**:

- **Do Claude** ou **Do ChatGPT** e, em seguida, **Encontrar minhas habilidades**. A busca é feita nessa conta, no navegador da sua Machine.
- Ou importe uma habilidade sua: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Selecione as habilidades que quer e pressione **Importar selecionadas**. Só as instruções são importadas, nunca os scripts.

## Buscar no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma antes de instalá-la: elas são criadas por outras pessoas, não pela The Machine.

## Quando uma habilidade aguarda sua aprovação

Uma linha no topo de **Tarefas** informa o motivo: sua Machine criou uma habilidade, alguém compartilhou uma ou uma das suas tem uma atualização. Se houver várias aguardando, a linha mostra quantas são e o nome da primeira.

**Ler** abre a habilidade ali mesmo e mostra para que serve, de onde veio e quais são as instruções. **Revisar** mostra o antes e o depois de uma atualização. Ative a habilidade com **Aprovar**, **Instalar** ou **Atualizar habilidade**, ou recuse com **Descartar** ou **Recusar**. Depois disso, a linha desaparece. Até você decidir, nada muda. As mesmas habilidades ficam no topo de **Aprendizado**, **Habilidades**.

## A partir das suas notas

Quando muitas das suas notas tratam do mesmo tipo de tarefa, uma tarefa sugere uma habilidade. Primeiro, ela verifica suas habilidades:

- Uma delas já faz esse trabalho: **Atualizar <skill>** mostra a habilidade e o que as notas ensinam, com as alterações destacadas. Só **Atualizar habilidade** aplica as mudanças.
- Uma delas tem relação com o assunto, mas é diferente: a tarefa explica o motivo em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades que sua Machine sugere em Aprendizado > Habilidades passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa e sua Machine a cria ali mesmo. Abra **Ler a habilidade** e pressione **Criar habilidade** (ou **Atualizar habilidade**, se você já tiver uma). Nada é instalado antes disso. Se você já a descartou em Aprendizado > Habilidades, a tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhar uma habilidade

Compartilhe uma habilidade com uma pessoa amiga ou colega de equipe. Ela poderá ler e decidir se quer instalá-la. Se você editar a habilidade depois, as alterações só serão enviadas se você compartilhar novamente.
