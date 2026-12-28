---
title: Habilidades
area: getting-started
summary: Guias que sua Machine segue. Crie as suas, importe do Claude ou do ChatGPT ou encontre uma no ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: abcea988767e59ea
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como "responder a dúvidas sobre preços". Ela contém apenas instruções: nunca muda o que sua Machine tem permissão para fazer.

## Criar uma habilidade

Em **Aprendizado**, **Habilidades**, toque em **Nova habilidade** ou **Começar de um exemplo**. Informe um **Nome**, **Quando usar** e as **Instruções**, depois toque em **Salvar**.

## Quando uma habilidade é usada

Toda tarefa que sua Machine prepara recebe a habilidade mais adequada, sem você precisar pedir: ela pode ter o nome do quadro, projeto ou título da tarefa, por extenso. Suas outras habilidades também aparecem junto, então uma habilidade para esse tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também é seguida.

## Executar uma habilidade por conta própria

Escolha **Executar quando…** em uma habilidade e diga o que a inicia, como "quando um cliente relatar um erro". Também pode ser algo recorrente, como "toda segunda-feira às 9h". **Testar** abre a habilidade em [Rotinas](routines.md) e a testa com mensagens anteriores suas. Lá, **Teste na mais recente** aplica a habilidade a uma delas e mostra o resultado. Nada é enviado ou salvo. Também é possível testar uma habilidade desativada.

**Adicionar** cria uma rotina que sempre segue essa habilidade. As rotinas só leem e preparam rascunhos: se uma habilidade terminar enviando ou publicando algo, ela para em um rascunho para você.

Quando uma rotina é executada por conta própria, um rascunho aparece como uma tarefa marcada **Da sua rotina**. Qualquer outro resultado aparece no cartão da rotina em Rotinas. Para interrompê-la, escolha **Pausar** ou **Parar** no menu ⋯ do cartão, ou desative a habilidade. Depois de duas execuções malsucedidas, a rotina aguarda a habilidade. Ao reativá-la, essa espera é cancelada. Uma rotina pausada continua pausada.

## Usar uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. O acesso de **Ler** é suficiente.

Todas as fontes precisam estar dentro do escopo da conexão, inclusive mensagens relacionadas que foram lidas durante a preparação, além das mensagens da própria tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você criou, precisa ter acesso aos dois.

Habilidades desativadas, aguardando aprovação, criadas com base em notas ou baseadas em fontes privadas, ausentes ou não registradas ficam na sua Machine. Uma resposta é privada quando a conversa está vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois da sua aprovação.

## Importar

Toque em **Importar**:

- **Do Claude** ou **Do ChatGPT** e, depois, em **Encontrar minhas habilidades**. A busca é feita nessa conta, no navegador da sua Machine.
- Ou traga uma habilidade: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Escolha as habilidades que quiser e toque em **Importar selecionadas**. Só as instruções são importadas, nunca os scripts.

## Buscar no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma antes de instalar: elas são criadas por outras pessoas, não pela The Machine. Sem o OpenClaw, apenas as instruções da habilidade são importadas, nunca os scripts. Ela passa a fazer parte das suas habilidades, onde você pode editá-la.

## Quando uma habilidade aguarda sua aprovação

Uma linha no topo de **Tarefas** identifica a habilidade: sua Machine criou uma, alguém compartilhou uma ou uma das suas tem uma atualização. Se houver várias aguardando, a linha informa quantas são e identifica a primeira.

**Ler** abre a habilidade ali mesmo e mostra para que ela serve, de onde veio e suas instruções. **Revisar** mostra o antes e o depois de uma atualização. Ative-a com **Aprovar**, **Instalar** ou **Atualizar habilidade**, ou recuse com **Descartar** ou **Recusar**. Depois, a linha desaparece. Até você decidir, nada muda. As mesmas habilidades ficam no topo de **Aprendizado**, **Habilidades**.

## A partir das suas notas

Quando muitas das suas notas falam sobre um tipo de tarefa, uma tarefa sugere uma habilidade. Primeiro, ela verifica suas habilidades:

- Uma habilidade já faz esse trabalho: **Atualizar <skill>** mostra essa habilidade com o que as notas ensinam e destaca as mudanças. Só **Atualizar habilidade** altera a habilidade.
- Uma habilidade é relacionada, mas diferente: a tarefa explica como em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades que sua Machine sugere em Aprendizado > Habilidades passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa e sua Machine a cria ali mesmo. Abra **Ler a habilidade** e toque em **Criar habilidade** (ou em **Atualizar habilidade** se já tiver uma). Nada é instalado antes disso. A tarefa é concluída, a menos que ainda haja algo pendente nela, como uma resposta para enviar. Nesse caso, ela continua aberta.

Descartou a habilidade em Aprendizado > Habilidades? A tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhar uma habilidade

Compartilhe uma habilidade com um amigo ou colega de equipe. Essa pessoa pode lê-la e decidir se quer instalá-la. Edições posteriores só chegam até ela se você compartilhar de novo.
