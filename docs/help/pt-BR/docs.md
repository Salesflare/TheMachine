---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam seu OK.
covers: connector:docs
code: connectors/docs.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 21ac52a617660d7b
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada ou no seu próprio computador. Não é preciso conectar o Outlook. Para Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu OneDrive, que fica armazenado como conhecimento (veja abaixo).

A primeira sincronização inclui os últimos 7 dias. Cada item tem links para as pessoas e os projetos do seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela guarda

Sua Machine guarda o texto dos seus documentos para saber o que há neles quando trabalha em uma tarefa. Não é preciso ativar nada.

- Do Microsoft OneDrive: os arquivos do Word no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os que ela criou. Ela não vê o restante do seu Drive.

Ela mantém os documentos atualizados: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Depois da primeira sincronização, documentos mais antigos também são importados, alguns de cada vez.

Você encontra esses documentos na Busca. O trabalho de uma tarefa usa apenas documentos da própria área dela, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, enviado para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários deixam sua Machine.

Arquivos do Word compartilhados com você por outras pessoas, documentos em drives compartilhados, planilhas, apresentações e PDFs não são armazenados. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos compartilhados com você por outras pessoas

A partir de novembro de 2026, a Microsoft deixará de listar esses arquivos. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte o [Outlook](microsoft.md) também e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem um e-mail não são identificados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê esse documento apenas enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDFs e arquivos de texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link para você. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Ela não consegue ler o texto de um PDF digitalizado.

Ela pode preparar uma resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem seu OK.

Para usar sua Machine apenas para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento imediatamente quando a tarefa ou uma habilidade pede isso. O documento é particular e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link aguarda seu OK.
- Ela apenas prepara alterações em um documento existente. Pressione **Revisar alterações** para ver cada parágrafo antes e depois, e depois **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém tiver feito alterações nesse meio-tempo, nada será escrito e a tarefa avisa você. Peça um novo rascunho.
- No Talk, ela lê toda a alteração em voz alta e aguarda uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço após os parágrafos. Um novo documento do Google Docs já vem com esse espaço. **Revisar alterações** mostra cada alteração.

Quando escreve em uma página de outra pessoa, como um item de lista ou artigo, ela primeiro lê os itens que já estão lá e segue os títulos, as seções, o tamanho e o tom deles. Ela não pode criar tabelas, e imagens, alterações controladas e campos continuam como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos documentos do Google Docs. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, se sua Machine puder usá-lo.

Se o documento não for a última etapa, como no caso de uma resposta com o link dele, a tarefa continua aberta e prepara essa etapa para seu OK.

A edição fica disponível quando você conecta a conta. Uma conexão antiga que permite apenas leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela pede

A Microsoft pede seu OK uma vez para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda seu OK na tarefa. O acesso ao seu e-mail e calendário não muda.

Se você retirar esse OK mais tarde, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita a leitura e a edição dos seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará você.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede permissão para ver e editar os documentos que você indicar e criar novos. Não é preciso conectar o Gmail, e o acesso ao Gmail não muda.

Depois, sua Machine:

- Lê um documento do Google Docs vinculado às mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha na tarefa.
- Prepara alterações nesse documento. Cada uma aguarda seu OK, como explicado acima.
- Cria novos documentos particulares no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo pela conexão que consegue abri-lo e pode alterá-lo.

Ela guarda o texto dos documentos que você escolheu para ela e dos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Ela só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar mais, seria preciso ter acesso ao seu Drive inteiro, mas ela não pede isso.

## Google Sheets e Slides

Se Google Docs mostrar **Permitir acesso ao Sheets e ao Slides** em **Conexões**, pressione essa opção e permita o acesso aos dois. O Google pede permissão para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê um arquivo do Google Sheets ou Slides vinculado às mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha na tarefa:

- Em uma planilha, primeiro a aba ou as células vinculadas e depois as outras abas, até o limite de 2.000 células. Uma fórmula aparece como seu valor. Abas ocultas só são lidas quando são vinculadas ou quando você pede.
- Em apresentações, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois de ler esses arquivos, sua Machine também pode alterar um arquivo do Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o resultado e nada é escrito até você pressionar **Salvar**.

O Google permite que ela altere apenas os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma aba, linhas adicionadas abaixo da última linha ou uma nova aba. Cada célula mostra o antes e o depois. Os valores são inseridos como texto. Uma fórmula só é inserida como fórmula quando a tarefa pede isso.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém tiver alterado essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisa você.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint continuam como estão.

Para um arquivo grande, peça no chat a aba, as células ou os slides que você quer. Se um arquivo for particular de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisa você. Um link do Google Drive funciona da mesma forma quando leva a um documento do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo documento do Google Docs em uma conta do Gmail que esteja conectada e já tenha acesso ao Drive. Ela não lê seus outros documentos do Google Docs nem os comentários deles. Em **Documentos e arquivos**, a conexão aparece como Google Docs nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê um arquivo do Google Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google negar o acesso, ative a API do Google Sheets ou Slides no projeto do Google dessa conta.

## Trabalho ou pessoal

Ela segue a indicação Trabalho ou Pessoal da conexão, como acontece com o e-mail. Documentos de Trabalho podem chegar ao Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos pessoais nunca chegam lá.

## Remover

Abra **Conexões**, escolha Microsoft OneDrive ou Google Docs, selecione **Detalhes** e pressione **Desconectar**. Ela para de ler. O que já tiver sido importado continua na sua Machine. Em uma Machine hospedada, **Desconectar ↗** abre sua página de configuração, onde fica o acesso à conta.
