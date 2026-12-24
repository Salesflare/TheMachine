---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05fd7d06f821e9b9
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para saber mais sobre o Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além dos comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, que fica salvo como conhecimento (veja abaixo).

A primeira sincronização considera os últimos 7 dias. Cada item tem um link para as pessoas e os projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela mantém

Sua Machine mantém o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Não é preciso ativar nada.

- Do Microsoft OneDrive: os arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os que ela criou. Ela não vê o restante do seu Drive. Se você der acesso ao Drive inteiro, ela também terá acesso às suas planilhas (a primeira guia) e apresentações.

Ela mantém tudo atualizado: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Depois da primeira sincronização, documentos mais antigos também são importados, alguns de cada vez.

Ela mantém o documento inteiro, mesmo que seja longo, dividido em partes, e sabe onde cada parte fica: no título da seção, na página do PDF ou nas células da planilha. Uma pergunta, o trabalho de uma tarefa e uma IA conectada com **Mensagens** ativadas recebem a parte que responde, não apenas o começo do documento.

A Busca também encontra esses documentos. O trabalho de uma tarefa usa somente documentos da própria área, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, movido para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários dele são removidos da sua Machine. Se uma verificação de login do Google falhar, uma cópia salva não será removida.

Arquivos que outras pessoas compartilham com você no OneDrive, arquivos em unidades compartilhadas, PDFs digitalizados e outros tipos de arquivo não são mantidos. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos que outras pessoas compartilham com você

A Microsoft deixará de listar esses arquivos em novembro de 2026. A partir daí, os compartilhamentos e as menções em arquivos de outras pessoas só chegarão à sua Machine pelos e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem e-mail não serão detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento e somente enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Ela não consegue ler o texto de um PDF digitalizado.

Ela pode preparar uma resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua aprovação.

Para usar a integração apenas para realizar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link dele fica aguardando sua aprovação.
- Ela apenas prepara alterações em documentos existentes. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém tiver alterado o documento nesse meio-tempo, nada será escrito e a tarefa avisará. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e espera uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar novamente.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço depois dos parágrafos. Um novo documento do Google Docs já vem com esse espaço. **Revisar alterações** mostra cada alteração.

Quando escreve em uma página de outra pessoa, como um item de lista ou artigo, ela primeiro lê os itens existentes e segue os títulos, as seções, o tamanho e o tom deles. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho fica na conta da empresa, nunca em uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos documentos do Google Docs. Se nenhuma conta for adequada, a tarefa informa o que você precisa conectar para Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Se o documento não for a última etapa, como no caso de uma resposta com o link dele, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição vem junto com a conexão. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione uma vez e aceite.

## O que ela pede

A Microsoft pede sua aprovação para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa aprovação depois, o Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir as edições, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pedirá permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Depois, sua Machine:

- Lê um documento do Google Docs vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha na tarefa.
- Prepara alterações nesse documento. Cada alteração aguarda sua aprovação, como explicado acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo pela conexão que puder abri-lo e talvez alterá-lo.

Ela mantém o texto dos documentos que você escolheu e dos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Ela só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar mais, precisaria ter acesso ao seu Drive inteiro, o que ela não solicita.

## Google Sheets e Slides

Se **Google Docs** em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso a ambos. O Google pedirá permissão para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê uma planilha ou apresentação do Google vinculada às mensagens de uma tarefa ou colada no chat dela, somente enquanto trabalha na tarefa:

- Em uma planilha, ela lê primeiro a guia ou as células vinculadas e, em seguida, as outras guias, até 2.000 células. Uma fórmula aparece como seu valor. Guias ocultas só são lidas quando há um link para elas ou quando alguém pede.
- Em apresentações, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine os lê, ela também pode alterar uma planilha ou apresentação do Google vinculada a uma tarefa ou colada no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será alterado e nada é escrito até você pressionar **Salvar**.

O Google permite que ela altere apenas os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. Você precisa fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas depois da última linha ou uma nova guia. Cada célula mostra o antes e o depois. Os valores são inseridos como texto. Uma fórmula só é inserida como fórmula quando a tarefa pede.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém tiver alterado essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Se o arquivo for grande, peça no chat a guia, as células ou os slides que você quer. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisará. Um link do Google Drive funciona da mesma forma quando leva a um documento, uma planilha ou uma apresentação do Google.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um documento do Google Docs em uma conta do Gmail que esteja conectada no computador e já tenha acesso ao Drive. Ela não lê seus outros documentos do Google Docs nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê uma planilha ou apresentação do Google vinculada a uma tarefa ou colada no chat dela, se esse login do Google já tiver acesso ao Drive, ao Sheets ou ao Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google negar o acesso, ative a API do Google Sheets ou do Slides no próprio projeto do Google usado nesse login.

## Pessoas e projetos

A página de uma pessoa, organização ou projeto lista os **Documentos**, começando pelos mais recentes. Cada um abre no aplicativo correspondente. Um anexo abre a mensagem em que chegou, e uma nota sem link abre aqui mesmo.

Documentos das suas mensagens, sem nenhum acesso adicional:

- Links para arquivos do Google Docs, Sheets, Slides e Drive, arquivos do OneDrive e SharePoint e páginas do Notion, Figma e Dropbox, em e-mails, chats e convites de reunião.
- Arquivos anexados a uma mensagem: PDF, Word, Excel, PowerPoint e outros. Imagens e logotipos não são listados.
- Arquivos compartilhados com você pelos próprios e-mails do Google ou da Microsoft, na página da pessoa que compartilhou o arquivo.

Um documento aparece na página de alguém quando essa pessoa enviou o documento para você ou quando você o enviou para ela e para, no máximo, outras quatro pessoas. Estar em Cc não conta, assim como newsletters, e-mails automáticos ou mensagens enviadas para mais de 20 pessoas. Os arquivos de uma reunião aparecem na página de quem a organizou e na página dos participantes quando há, no máximo, cinco.

Cada documento aparece uma vez, com a informação de quem o compartilhou por último e quando. Se suas mensagens não indicarem o nome do documento, você verá onde ele foi enviado, como **Em: renovação do primeiro trimestre**. Se não houver assunto, ele não será listado.

Documentos mantidos pela sua Machine, como seus arquivos do Word, documentos do Google Docs escolhidos, páginas do [Notion](notion.md) e notas do [Obsidian](obsidian.md):

- Aparecem na página da pessoa que é dona do documento ou fez a última edição e na página da organização dela.
- Aparecem na página de quem é o assunto do documento: o título ou os nomes das pastas mencionam a pessoa, ou o texto volta a falar dela. Só o primeiro nome não basta. Se duas pessoas tiverem o mesmo nome e o documento não indicar qual delas, ele não aparecerá em nenhuma das páginas.
- Aparecem na página de um projeto quando as mensagens dele têm um link para o documento do Google Docs, ou quando o documento tem o nome do projeto ou fala sobre ele.

Isso não usa IA e não tem custo adicional. Depois de uma atualização, suas mensagens e notas mais antigas são lidas aos poucos, então uma página pode levar algumas horas para ficar completa.

A preparação de uma tarefa usa os documentos mantidos que pertencem às pessoas envolvidas ou foram editados por elas, além dos documentos do projeto.

Só são listados documentos que você pode abrir. Um documento ou nota Pessoal nunca aparece em uma página de Trabalho, e um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não entram no Graph da sua equipe, e uma IA conectada não recebe essa lista.

## Trabalho ou Pessoal

A conexão segue a categoria Trabalho ou Pessoal, como acontece com o e-mail. Documentos de Trabalho podem chegar ao Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem nele.

## Remover a conexão

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A conexão para de ler os arquivos. O que ela já importou permanece. Em uma Machine hospedada, **Remover ↗** abre a conexão na página de configuração: pressione **Remover** lá.
