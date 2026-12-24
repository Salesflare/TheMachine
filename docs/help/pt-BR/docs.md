---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 040927963beb9a14
---
## O que ela lê

A **Microsoft OneDrive** lê seus arquivos do Word no OneDrive, numa Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, incluindo comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, que fica salvo como conhecimento (veja abaixo).

A primeira sincronização cobre os últimos 7 dias. Cada item leva às pessoas e aos projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela mantém

Sua Machine mantém o texto dos seus documentos para saber o que eles contêm quando trabalha numa tarefa. Não é necessário ativar nada.

- Do Microsoft OneDrive: arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os que ela criou. Ela não vê o restante do seu Drive. Com acesso a todo o seu Drive, também vê suas Sheets (a primeira aba) e Slides.

Ela mantém os documentos atualizados: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Documentos mais antigos também são importados, alguns por vez, depois da primeira sincronização.

Ela mantém documentos longos na íntegra, divididos em partes, e sabe onde cada parte está: o título, a página de um PDF ou as células de uma planilha. Uma pergunta, o trabalho de uma tarefa e uma IA conectada com **Mensagens** ativadas recebem a parte que responde à pergunta, não apenas o início do documento.

A Busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da área dela, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, vai para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine. Se uma verificação de login do Google falhar, uma cópia salva não será removida.

Arquivos que outras pessoas compartilham com você no OneDrive, arquivos em drives compartilhados, PDFs digitalizados e outros tipos de arquivo não são mantidos. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos que outras pessoas compartilham com você

A Microsoft deixará de listar esses arquivos em novembro de 2026. Depois disso, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por meio dos e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem um e-mail não serão detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê esse documento enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDFs e arquivos de texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa em sites do SharePoint nem em arquivos compartilhados com você. Não consegue ler o texto de um PDF digitalizado.

Ela pode criar um rascunho de resposta a um comentário. Como o Word não permite publicar respostas de fora do aplicativo, você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo nem altera um documento sem sua aprovação.

Para usá-la apenas para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede um. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link aguarda sua aprovação.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento como estava quando você o viu. Se alguém o tiver alterado nesse meio-tempo, nada será escrito, e a tarefa avisará você. Peça um novo rascunho.
- No Talk, ela lê toda a alteração em voz alta e aguarda um sim claro.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaçamento depois dos parágrafos. Um novo documento do Google já vem com esse espaçamento. **Revisar alterações** mostra cada alteração.

Quando escreve numa página de outra pessoa, como um item da lista ou um artigo, ela primeiro lê os itens existentes e segue os títulos, as seções, o tamanho e o tom deles. Não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos Google Docs. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Se o documento não for a última etapa, como uma resposta com o link dele, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição é incluída ao conectar a conta. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione uma vez e aceite.

## O que ela pede

A Microsoft pede uma única autorização: ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa. O acesso ao seu e-mail e calendário não muda.

Se essa autorização for revogada mais tarde, o Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Numa Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará você.

## Google Docs

Numa Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pedirá autorização para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao seu Gmail não muda.

Depois, sua Machine:

- Lê um Google Doc com link nas mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada alteração aguarda sua aprovação, como descrito acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo usando uma conexão que consiga abri-lo e talvez alterá-lo.

Ela mantém o texto dos documentos que você escolheu e dos que criou, como descrito acima. Não pesquisa no restante do seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para ver mais, precisaria de acesso a todo o seu Drive, mas ela não solicita esse acesso.

## Google Sheets e Slides

Se o Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso a ambos. O Google pedirá autorização para que sua Machine veja seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê uma planilha do Google ou um arquivo do Slides com link nas mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha nessa tarefa:

- De uma planilha, primeiro a aba ou as células com link e, depois, as outras abas, até 2.000 células. Uma fórmula aparece como seu valor. As abas ocultas só são lidas quando têm um link ou quando alguém pede.
- Dos slides, o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine os lê, ela também pode alterar um arquivo do Sheets ou do Slides com link numa tarefa ou colado no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que mudou e nada é escrito até você pressionar **Salvar**.

O Google só permite que ela altere os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. Isso precisa ser feito uma vez para cada arquivo.

- Numa planilha: novos valores para células de uma aba, linhas adicionadas abaixo da última linha ou uma nova aba. Cada célula mostra o antes e o depois. Os valores são inseridos como texto. Uma fórmula só é inserida como fórmula quando a tarefa pede isso.
- Nos slides: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como estava quando você o viu. Se alguém tiver alterado essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará você.

A formatação, os gráficos, as imagens e os arquivos do Excel ou do PowerPoint permanecem como estão.

Para um arquivo grande, especifique no chat a aba, as células ou os slides a que se refere. Se um arquivo for privado de outra pessoa, estiver excluído ou for um arquivo do Excel ou do PowerPoint, a tarefa avisará você. Um link do Google Drive funciona da mesma forma quando leva a um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo Google Doc numa conta do Gmail conectada ali que já tenha acesso ao Drive. Ela não lê seus outros Google Docs nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê um arquivo do Sheets ou do Slides com link numa tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google não permitir o acesso, ative a API do Google Sheets ou do Slides no projeto do Google dessa própria conta.

## Pessoas e projetos

A página de uma pessoa, organização ou projeto lista os **Documentos**, começando pelos mais recentes. Cada um abre no aplicativo correspondente. Um anexo abre a mensagem em que chegou, e uma nota sem link abre aqui mesmo.

Documentos das suas mensagens, sem precisar de acesso adicional:

- Links para arquivos do Google Docs, Sheets, Slides e Drive, arquivos do OneDrive e SharePoint e páginas do Notion, Figma e Dropbox em e-mails, chats e convites de reunião.
- Arquivos anexados a uma mensagem: PDF, Word, Excel, PowerPoint e similares. Imagens e logotipos não aparecem na lista.
- Arquivos compartilhados com você pelos e-mails enviados pelo próprio Google ou pela Microsoft, listados na página de quem compartilhou o arquivo.

Um documento é associado a uma pessoa quando ela o enviou a você ou quando você o enviou a ela e a, no máximo, outras quatro pessoas. Estar em Cc não conta, assim como newsletters, e-mails automáticos ou mensagens enviadas a mais de 20 pessoas. Os arquivos de uma reunião são associados à pessoa que a organizou e às pessoas participantes quando há, no máximo, cinco.

Cada documento aparece uma vez, com a informação de quem o compartilhou por último e quando. Se suas mensagens não indicarem o nome do documento, você verá onde ele foi enviado, como **Em: renovação do 1º trimestre**. Se não houver assunto, ele não será listado.

Documentos que sua Machine mantém, como seus arquivos do Word, Google Docs selecionados, páginas do [Notion](notion.md) e notas do [Obsidian](obsidian.md):

- Aparecem na página da pessoa que é dona do documento ou que o editou por último e na página da organização dela.
- Aparecem na página de quem é mencionado no documento: o título ou os nomes das pastas mencionam a pessoa, ou o texto fala dela repetidamente. Só o primeiro nome não basta. Se duas pessoas tiverem o mesmo nome e o documento não indicar de qual delas se trata, ele não aparece em nenhuma das páginas.
- Aparecem na página de um projeto quando as mensagens dele têm um link para o Google Doc ou quando o documento tem o nome do projeto ou é sobre ele.

Isso não usa IA e não tem custo adicional. Depois de uma atualização, suas mensagens e notas mais antigas são lidas aos poucos, então uma página pode levar algumas horas para ser preenchida.

A preparação de uma tarefa usa os documentos mantidos que pertencem às pessoas envolvidas ou que foram editados por elas, além dos documentos do projeto.

Só são listados documentos que você pode abrir. Um documento ou uma nota Pessoal nunca aparece numa página de Trabalho, e um documento de Trabalho nunca aparece numa página Pessoal. Os documentos não aparecem no Graph da sua equipe, e uma IA conectada não recebe essa lista.

## Trabalho ou pessoal

A classificação segue a conexão, como acontece com os e-mails: Trabalho ou Pessoal. Documentos de Trabalho podem aparecer no Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem lá.

## Desconectar

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. Ela deixará de ler os documentos. O conteúdo que já importou permanecerá. Numa Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o login.
