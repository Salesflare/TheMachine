---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam seu OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 0ecdab9852476639
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para usar o Google Docs, veja abaixo. Ela traz:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.

A primeira sincronização inclui os últimos 7 dias. Cada item tem links para as pessoas e os projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## Arquivos que outras pessoas compartilham com você

A Microsoft deixará de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem e-mail não são detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento e só enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e fornece o link. Não pesquisa em sites do SharePoint nem em arquivos compartilhados com você. Ela não consegue ler o texto de um PDF digitalizado.

Ela pode criar um rascunho de resposta a um comentário. Como o Word não permite publicar respostas de fora do aplicativo, você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem seu OK.

Para usar a integração apenas para executar tarefas, desative **Traz sinais** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. O compartilhamento ou envio do link aguarda seu OK.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Se você pedir uma alteração no chat da tarefa, ela será feita na hora.
- Ela só escreve no documento como estava quando você o viu. Se alguém o alterar nesse meio-tempo, nada será escrito e a tarefa avisará. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e aguarda um sim claro.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar novamente.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço após os parágrafos. Um novo documento do Google Docs já vem com esse espaço. **Revisar alterações** mostra cada mudança.

Quando escreve em uma página de outra pessoa, como um item de uma lista ou um artigo, ela primeiro lê os itens existentes e segue os títulos, as seções, o tamanho e o tom. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos documentos do Google Docs. Se nenhuma conta for adequada, a tarefa informa o que conectar para o Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Se o documento não for a última etapa, como no caso de uma resposta com o link dele, a tarefa continua aberta e prepara essa etapa para seu OK.

A edição é incluída ao conectar a conta. Uma conexão antiga que permite apenas leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela pede

A Microsoft pede seu OK para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda seu OK na tarefa correspondente. O acesso ao seu e-mail e calendário não muda.

Se você retirar esse OK depois, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir alterações, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pedirá permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Depois, sua Machine:

- Lê um documento do Google Docs vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada uma aguarda seu OK, como explicado acima.
- Cria documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo pela conexão que consegue abri-lo e talvez alterá-lo.

Ela não pesquisa no seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para ver mais, seria necessário acessar todo o seu Drive, o que ela não pede.

## Google Sheets e Slides

Se o Google Docs mostrar **Permitir acesso ao Sheets e ao Slides** em **Conexões**, pressione essa opção e permita o acesso a ambos. O Google pedirá permissão para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê uma planilha do Google Sheets ou um arquivo do Slides vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa:

- Em uma planilha, ela lê primeiro a guia ou as células vinculadas e depois as outras guias, até o limite de 2.000 células. Uma fórmula aparece como seu valor. Guias ocultas só são lidas quando estão vinculadas ou quando você pede.
- Nos slides, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine conseguir lê-los, o Google Docs também poderá mostrar **Permitir edições em Sheets e Slides**. Pressione essa opção e permita o acesso a ambos. Assim, sua Machine poderá alterar um arquivo do Sheets ou do Slides vinculado a uma tarefa ou colado no chat dela, do mesmo modo que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será feito, e nada é gravado até você pressionar **Salvar**.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas abaixo da última linha ou uma nova guia. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pedir.
- Nos slides: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como estava quando você o viu. Se alguém alterar essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Se o arquivo for grande, peça no chat a guia, as células ou os slides que você quer. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisará. Um link do Google Drive funciona da mesma forma quando leva a um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um documento do Google Docs em uma conta do Gmail conectada ali que já tenha acesso ao Drive. Ela não lê seus outros documentos do Google Docs nem os comentários deles. **Documentos e arquivos** mostra a conexão do Google Docs nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê uma planilha do Google Sheets ou um arquivo do Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, ao Sheets ou ao Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google não permitir, ative a API do Google Sheets ou do Slides no projeto do Google dessa própria conta.

## Trabalho ou pessoal

Assim como acontece com o e-mail, ela segue o rótulo Trabalho ou Pessoal da conexão. Os documentos de Trabalho podem chegar ao Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Os documentos pessoais nunca chegam lá.

## Remover a conexão

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. Ela deixará de ler os arquivos. O conteúdo que já trouxe continuará disponível. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica a conexão.
