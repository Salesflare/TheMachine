---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: cf10ef848664125c
---
## O que a integração lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada ou no seu próprio computador. Não é preciso conectar o Outlook. Para saber mais sobre o Google Docs, veja abaixo. A integração importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.

A primeira sincronização busca itens dos últimos 7 dias. Cada item leva às pessoas e aos projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## Arquivos que outras pessoas compartilham com você

A Microsoft deixará de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um e-mail abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem e-mail não são detectados.

## O que a integração pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê aquele documento, somente enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Não consegue ler o texto de um PDF digitalizado.

Ela pode criar um rascunho de resposta a um comentário. Como o Word não permite publicar respostas de fora do aplicativo, você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua aprovação.

Para usar a integração só para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. O compartilhamento do documento ou o envio do link aguardam sua aprovação.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois, e então pressione **Salvar**. Uma alteração que você pede no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém o alterar nesse meio-tempo, nada será escrito e a tarefa avisará. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e espera um sim claro.
- Se a Microsoft ou o Google não permitir a criação de um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode formatar o texto: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebras de página e espaçamento depois dos parágrafos. Um novo documento do Google já vem com esse espaçamento. **Revisar alterações** mostra cada alteração.

Ao escrever em uma página de outra pessoa, como um item de lista ou artigo, ela primeiro lê os itens existentes e segue os títulos, as seções, o tamanho e o tom deles. Ela não cria tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho fica na conta da empresa, nunca em uma conta pessoal. No seu próprio computador, uma conta do Google conectada para o Gmail com acesso ao Drive também pode receber novos documentos do Google. Se nenhuma conta for adequada, a tarefa informa o que conectar para o Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Quando o documento não é a última etapa, como no caso de uma resposta com o link, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição é habilitada ao conectar a conta. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que a integração pede

A Microsoft pede uma única aprovação para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa aprovação depois, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar a integração

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione Entrar com a Microsoft e permita a leitura e edição dos seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir as edições, a integração avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede permissão para ver e editar os documentos que você indicar e criar novos. Não é preciso conectar o Gmail, e o acesso ao Gmail não muda.

Depois disso, sua Machine:

- Lê um documento do Google vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada uma aguarda sua aprovação, como descrito acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo usando uma conexão que consiga abri-lo e que possa alterá-lo.

Ela não pesquisa no seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar mais conteúdo, seria necessário ter acesso ao seu Drive inteiro, algo que ela não pede.

## Google Sheets e Slides

Se Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso aos dois. O Google pede permissão para que sua Machine veja seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois disso, sua Machine também lê um arquivo do Google Sheets ou Slides vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa:

- Em uma planilha, lê primeiro a aba ou as células vinculadas e, depois, as outras abas, até o limite de 2.000 células. Uma fórmula aparece como seu valor. Abas ocultas só são lidas quando são vinculadas ou quando alguém pede.
- Em apresentações, lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois de ler esses arquivos, sua Machine também pode alterar um arquivo do Sheets ou Slides vinculado a uma tarefa ou colado no chat dela. O processo é o mesmo usado para alterar um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será alterado e nada é escrito até você pressionar **Salvar**.

O Google só permite que ela altere os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma aba, linhas adicionadas depois da última linha ou uma nova aba. Cada célula mostra o antes e o depois. Os valores são inseridos como texto. Uma fórmula só é inserida como fórmula quando a tarefa pede isso.
- Em uma apresentação: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém alterar as células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Se o arquivo for grande, peça no chat a aba, as células ou os slides específicos. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for do Excel ou PowerPoint, a tarefa avisará. Um link do Google Drive funciona da mesma forma quando aponta para um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo documento do Google em uma conta do Gmail que esteja conectada e já tenha acesso ao Drive. Ela não lê seus outros documentos do Google nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, na conta em questão. Ela também pode alterar um documento que criou nessa conta para uma tarefa.

Ela também lê um arquivo do Google Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google nem altera esses arquivos. Se o Google negar o acesso, ative a API do Google Sheets ou Slides no projeto do Google da própria conta conectada.

## Trabalho ou pessoal

A integração segue a indicação Trabalho ou Pessoal da conexão, como acontece com o e-mail. Os documentos de Trabalho podem chegar ao Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Os pessoais nunca chegam.

## Desconectar

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A integração para de ler os arquivos. O que ela já importou permanece. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o login.
