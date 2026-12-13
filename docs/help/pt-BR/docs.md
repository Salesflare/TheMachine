---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam seu OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: f737759347b1c7d6
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada ou no seu próprio computador. Não é necessário conectar o Outlook. Para Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, que fica guardado como conhecimento (veja abaixo).

A primeira sincronização inclui os últimos 7 dias. Cada item leva às pessoas e aos projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela guarda

Sua Machine guarda o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Você não precisa ativar nada.

- Do Microsoft OneDrive: os arquivos do Word no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os que ela criou. Ela não vê o restante do seu Drive.

Ela mantém tudo atualizado: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Depois da primeira sincronização, documentos mais antigos também são importados, alguns de cada vez.

Sua busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da própria área, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, enviado para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine.

Arquivos do Word compartilhados com você, documentos em drives compartilhados, Sheets, Slides e PDFs não são guardados. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos compartilhados com você

A Microsoft vai parar de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails da própria Microsoft. Conecte o [Outlook](microsoft.md) também e mantenha esses e-mails ativados. Uma tarefa criada a partir de um deles abre o e-mail, e o botão leva ao arquivo. Um compartilhamento ou uma menção sem e-mail não aparece.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê esse documento apenas enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa em sites do SharePoint nem em arquivos compartilhados com você. Ela não consegue ler o texto de um PDF digitalizado.

Ela pode preparar uma resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você copia o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem seu OK.

Para usar a integração apenas para fazer coisas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é particular e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link aguarda seu OK.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento da forma como você o viu. Se alguém o alterou nesse meio-tempo, nada é escrito, e a tarefa avisa. Peça um novo rascunho.
- No Talk, ela lê toda a alteração em voz alta e aguarda um sim claro.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebras de página e espaço após os parágrafos. Um novo Google Doc recebe esse espaço automaticamente. **Revisar alterações** mostra cada mudança.

Quando escreve em uma página de outra pessoa, como um item da lista ou um artigo, ela primeiro lê o conteúdo que já está lá e segue os títulos, as seções, o tamanho e o tom. Ela não consegue criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos Google Docs. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, quando disponível na sua Machine.

Quando o documento não é a última etapa, como no caso de uma resposta com o link do documento, a tarefa continua aberta e prepara essa etapa para seu OK.

A edição vem junto com a conexão. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela pede

A Microsoft pede seu OK uma vez para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda seu OK na tarefa correspondente. O acesso ao seu e-mail e calendário não muda.

Se você retirar esse OK depois, o Microsoft OneDrive mostra **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador conectado à sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Depois disso, sua Machine:

- Lê um Google Doc vinculado às mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada uma aguarda seu OK, como explicado acima.
- Cria novos documentos particulares no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo por meio de uma conexão que consiga abri-lo e possa alterá-lo.

Ela guarda o texto dos documentos que você escolheu para ela e dos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar outros documentos, ela precisaria ter acesso ao seu Drive inteiro, mas não pede esse acesso.

## Google Sheets e Slides

Se o Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso aos dois. O Google pede permissão para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois disso, sua Machine também lê um arquivo do Google Sheets ou Slides vinculado às mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha nessa tarefa:

- Em uma planilha, primeiro a guia ou as células vinculadas e depois as outras guias, até 2.000 células. Uma fórmula aparece como valor. Guias ocultas só são lidas quando o link aponta para elas ou quando alguém pede.
- Em apresentações, o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine os lê, ela também pode alterar um arquivo do Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, da mesma forma que altera um documento: apenas prepara a alteração, **Revisar alterações** mostra o que mudou, e nada é escrito até você pressionar **Salvar**.

O Google permite que ela altere apenas os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas abaixo da última linha ou uma nova guia. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pede.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo da forma como você o viu. Se alguém alterou essas células ou os slides nesse meio-tempo, nada é escrito, e a tarefa avisa.

A formatação, os gráficos, as imagens e os arquivos do Excel ou do PowerPoint permanecem como estão.

Para um arquivo grande, especifique no chat a guia, as células ou os slides a que se refere. Se o arquivo for particular de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou do PowerPoint, a tarefa avisa. Um link do Google Drive funciona da mesma forma quando aponta para um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo Google Doc em uma conta do Gmail que já esteja conectada e tenha acesso ao Drive. Ela não lê seus outros Google Docs nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê um arquivo do Google Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google não permitir, ative a API do Google Sheets ou Slides no próprio projeto do Google dessa conta.

## Pessoas e projetos

Cada documento que ela guarda também mostra a que lugar pertence:

- Na página da pessoa que é dona do documento ou fez a última edição e na página da organização dela. Sua Machine lê esses nomes diretamente do arquivo, nunca de quem tem acesso compartilhado.
- Na página de um projeto, quando as mensagens dele incluem um link para o Google Doc ou quando o título do documento é o nome do projeto. Arquivos do Word só são associados a um projeto pelo título.
- Na preparação de uma tarefa, quando ela é sobre essas pessoas ou esse projeto.

A página de um registro lista os documentos em **Documentos**, começando pela edição mais recente. Cada documento abre no Google Docs ou no Word.

Um documento Pessoal nunca aparece em uma página de Trabalho nem chega a uma tarefa de Trabalho, e um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe.

## Trabalho ou pessoal

A integração segue a classificação Trabalho ou Pessoal da conexão, como acontece com o e-mail. Documentos de Trabalho podem aparecer no Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem lá.

## Remover a conexão

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A integração para de ler. O que ela já importou permanece. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o login.
