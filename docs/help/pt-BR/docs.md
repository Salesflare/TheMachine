---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 3294287640404a79
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para o Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, armazenado como conhecimento (veja abaixo).

A primeira sincronização busca os últimos 7 dias. Cada item tem links para as pessoas e os projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela armazena

Sua Machine armazena o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Não é preciso ativar nada.

- Do Microsoft OneDrive: arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os documentos que ela criou. Ela não vê o restante do seu Drive. Com acesso a todo o seu Drive, também vê suas planilhas do Sheets (a primeira aba) e apresentações do Slides.

Ela mantém os documentos atualizados: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Documentos mais antigos também são importados, aos poucos, depois da primeira sincronização.

Ela armazena documentos longos por inteiro, em partes, e sabe onde cada parte fica: o título, a página de um PDF ou as células de uma planilha. Uma pergunta, o trabalho de uma tarefa e uma IA conectada com **Mensagens** ativadas recebem a parte que contém a resposta, não apenas o início.

A Busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da área correspondente, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, enviado para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine. Uma falha na verificação de acesso ao Google não remove uma cópia salva.

Arquivos que outras pessoas compartilham com você no OneDrive, arquivos em drives compartilhados, PDFs digitalizados e outros tipos de arquivo não são armazenados. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos que outras pessoas compartilham com você

A Microsoft vai parar de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Um compartilhamento ou uma menção sem e-mail não será detectado.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDFs e arquivos de texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Ela não consegue ler o texto de PDFs digitalizados.

Ela pode preparar uma resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo nem altera um documento sem sua aprovação.

Para usar a integração apenas para realizar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. O compartilhamento ou o envio do link aguardam sua aprovação.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois, e depois **Salvar**. Uma alteração que você pede no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém tiver alterado o documento nesse meio-tempo, nada será escrito e a tarefa avisará você. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e espera uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar novamente.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço depois dos parágrafos. Um novo documento do Google já recebe esse espaço automaticamente. **Revisar alterações** mostra cada alteração.

Quando escreve para a página de outra pessoa, como um item de uma lista ou um artigo, ela primeiro lê os itens que já estão lá e segue os títulos, as seções, o tamanho e o tom. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos documentos do Google. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, onde sua Machine puder usá-lo.

Quando o documento não é a última etapa, como no caso de uma resposta com o link, a tarefa permanece aberta e prepara essa etapa para sua aprovação.

A edição vem incluída ao conectar. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela pede

A Microsoft pede sua aprovação uma vez para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa correspondente. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa aprovação depois, o Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador vinculado à sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita a leitura e a edição dos seus arquivos.

Se a Microsoft não permitir a leitura, a integração não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará você.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pedirá permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso à sua conta do Gmail não muda.

Depois disso, sua Machine:

- Lê um documento do Google vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada alteração aguarda sua aprovação, como explicado acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo usando uma conexão que consiga abri-lo e tenha permissão para alterá-lo.

Ela armazena o texto dos documentos que você escolheu e dos documentos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Ela só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar outros documentos, seria necessário ter acesso a todo o seu Drive, algo que ela não pede.

## Google Sheets e Slides

Se o Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso aos dois. O Google pedirá permissão para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois disso, sua Machine também lê uma planilha do Google Sheets ou um arquivo do Slides vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa:

- De uma planilha, primeiro a aba ou as células vinculadas e, depois, as outras abas, até o limite de 2.000 células. Uma fórmula aparece como seu valor. Abas ocultas só são lidas quando são vinculadas ou solicitadas.
- De apresentações, o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar planilhas e apresentações

Depois de ler esses arquivos, sua Machine também pode alterar uma planilha do Sheets ou um arquivo do Slides vinculado a uma tarefa ou colado no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que mudou e nada é escrito até você pressionar **Salvar**.

O Google permite que ela altere apenas os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma aba, linhas adicionadas depois da última linha ou uma nova aba. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pede.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém tiver alterado essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará você.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Para um arquivo grande, peça no chat a aba, as células ou os slides que você quer. Se um arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisará você. Um link do Google Drive funciona da mesma forma quando leva a um documento, uma planilha ou uma apresentação do Google.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo documento do Google em uma conta do Gmail que esteja conectada ali e já tenha acesso ao Drive. Ela não lê seus outros documentos do Google nem os comentários deles. **Documentos e arquivos** mostra a integração como Google Docs, nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê uma planilha do Sheets ou um arquivo do Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google não permitir, ative a API do Google Sheets ou do Slides no projeto do Google dessa conta.

## Pessoas e projetos

Cada documento que ela armazena também mostra a que lugar pertence:

- Na página da pessoa que é dona do documento ou fez a última edição, e na página da organização dela. Sua Machine lê esses nomes diretamente do arquivo, nunca de quem tem acesso compartilhado.
- Na página de um projeto, quando as mensagens dele têm um link para o documento do Google ou quando o título do documento é o nome do projeto. Arquivos do Word só são associados a um projeto pelo título.
- Na preparação de uma tarefa, quando ela é sobre essas pessoas ou esse projeto.

A página de um registro lista esses documentos em **Documentos**, começando pela edição mais recente. Cada documento abre no Google Docs ou no Word.

Um documento Pessoal nunca aparece em uma página de Trabalho nem chega a uma tarefa de Trabalho, e um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe.

## Trabalho ou Pessoal

A integração segue a classificação Trabalho ou Pessoal da conexão, como acontece com o e-mail. Documentos de Trabalho podem aparecer no Graph da sua equipe de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem.

## Remover

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A integração para de ler. O conteúdo que ela já importou permanece. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o acesso à conta.
