---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 295f031ff9bbe8dd
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para o Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, guardado como conhecimento (veja abaixo).

A primeira sincronização busca os últimos 7 dias. Cada item tem links para as pessoas e os projetos do seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela guarda

Sua Machine guarda o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Você não precisa ativar nada.

- Do Microsoft OneDrive: os arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os que ela criou. Ela não vê o restante do seu Drive. Se tiver acesso ao Drive inteiro, também guarda suas planilhas (a primeira guia) e apresentações.

Ela mantém tudo atualizado: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Depois da primeira sincronização, documentos mais antigos também são importados, alguns por vez.

A Busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da área correspondente, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, vai para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine.

Arquivos compartilhados com você por outras pessoas no OneDrive, arquivos em unidades compartilhadas, PDFs digitalizados e outros tipos de arquivo não são guardados. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos compartilhados com você por outras pessoas

A Microsoft vai parar de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails da própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem e-mail não são detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento e somente enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDFs e arquivos de texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa em sites do SharePoint nem em arquivos compartilhados com você. Ela não consegue ler o texto de um PDF digitalizado.

Ela pode preparar uma resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua aprovação.

Para usar a conexão apenas para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link dele aguarda sua aprovação.
- Ela apenas prepara alterações em um documento existente. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, pressione **Salvar**. Se você pedir uma alteração no chat da tarefa, ela a faz na hora.
- Ela só escreve no documento conforme você o viu. Se alguém o alterar enquanto isso, nada será escrito, e a tarefa avisa você. Peça um novo rascunho.
- No modo Falar, ela lê toda a alteração em voz alta e espera um sim claro.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode formatar: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebras de página e espaço após os parágrafos. Um novo documento do Google Docs já vem com esse espaçamento. **Revisar alterações** mostra cada alteração.

Ao escrever em uma página de outra pessoa, como um item de lista ou artigo, ela primeiro lê o conteúdo existente e segue os títulos, as seções, o tamanho e o tom usados ali. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos documentos do Google Docs. Se nenhuma conta for compatível, a tarefa informa o que conectar para o Trabalho: Microsoft OneDrive ou Google Docs, se sua Machine puder usá-lo.

Se o documento não for a última etapa, como uma resposta com o link dele, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição é incluída ao conectar. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela pede

A Microsoft pede sua aprovação para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa correspondente. O acesso ao e-mail e ao calendário não muda.

Se você retirar essa aprovação depois, o Microsoft OneDrive mostra **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará você.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Depois, sua Machine:

- Lê um documento do Google Docs vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha na tarefa.
- Prepara alterações nesse documento. Cada uma aguarda sua aprovação, como explicado acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão com o Google Docs na área de uma tarefa, ela lê e altera um arquivo por meio de uma conexão que consiga abri-lo e tenha permissão para alterá-lo.

Ela guarda o texto dos documentos que você escolheu para ela e dos que criou, como explicado acima. Não pesquisa no restante do seu Drive. Ela só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar mais, seria necessário permitir o acesso ao Drive inteiro, algo que ela não pede.

## Google Sheets e Slides

Se o Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso aos dois. O Google pede permissão para que sua Machine veja seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê um arquivo do Google Sheets ou Slides vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha na tarefa:

- Em uma planilha, ela lê primeiro a guia ou as células vinculadas e, depois, as outras guias, até o limite de 2.000 células. Uma fórmula aparece com o valor resultante. Guias ocultas só são lidas quando há um link para elas ou quando alguém pede.
- Em apresentações, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois de ler esses arquivos, sua Machine também pode alterar um arquivo do Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o resultado, e nada é escrito até você pressionar **Salvar**.

O Google permite que ela altere apenas os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas abaixo da última linha ou uma nova guia. Cada célula mostra o antes e o depois. Os valores são inseridos como texto. Uma fórmula só é inserida como fórmula quando a tarefa pedir.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo conforme você o viu. Se alguém alterar essas células ou os slides enquanto isso, nada será escrito, e a tarefa avisa você.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Se o arquivo for grande, peça no chat a guia, as células ou os slides que você quer. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisa você. Um link do Google Drive funciona da mesma forma quando aponta para um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo documento do Google Docs em uma conta do Gmail que esteja conectada ali e já tenha acesso ao Drive. Ela não lê seus outros documentos do Google Docs nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, nessa conta. Ela também pode alterar um documento criado ali para uma tarefa.

Ela também lê um arquivo do Google Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google não permitir o acesso, ative a API do Google Sheets ou Slides no próprio projeto do Google dessa conta.

## Pessoas e projetos

Cada documento que ela guarda também mostra a que está relacionado:

- Na página da pessoa que é dona do documento ou fez a última edição, e na página da organização dela. Sua Machine lê esses nomes diretamente do arquivo, nunca de quem tem acesso compartilhado.
- Na página de um projeto, quando as mensagens dele incluem um link para o documento do Google Docs ou quando o título do documento é o nome do projeto. Arquivos do Word só são associados a um projeto pelo título.
- Na preparação de uma tarefa, quando ela é sobre essas pessoas ou esse projeto.

A página de um registro lista os documentos em **Documentos**, começando pela edição mais recente. Cada documento abre no Google Docs ou no Word.

Um documento Pessoal nunca aparece em uma página de Trabalho nem chega a uma tarefa de Trabalho. Da mesma forma, um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe.

## Trabalho ou pessoal

Ela segue a classificação Trabalho ou Pessoal da conexão, assim como acontece com o e-mail. Documentos de Trabalho podem aparecer no Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos pessoais nunca aparecem lá.

## Remover

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. Ela para de ler os documentos. O que já foi importado permanece. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o login.
