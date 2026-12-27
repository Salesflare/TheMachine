---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 1ea856aa8e3cc6af
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para o Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, armazenado como conhecimento (veja abaixo).

A primeira sincronização abrange os últimos 7 dias. Cada item tem links para as pessoas e os projetos no seu [Graph](graph.md). Um comentário que exige sua atenção vira uma tarefa.

## O que ela mantém

Sua Machine mantém o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Não é preciso ativar nada.

- Do Microsoft OneDrive: os arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os documentos que ela criou. Ela não acessa o restante do seu Drive. Com acesso a todo o seu Drive, ela acessa todos os seus Google Docs, além das suas planilhas (a primeira guia) e apresentações. No seu próprio computador, veja [Google Docs no seu próprio computador](docs.md#google-docs-on-your-own-computer).

Ela mantém os documentos atualizados: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Depois da primeira sincronização, documentos mais antigos também são importados, alguns por vez.

Ela mantém documentos longos na íntegra, divididos em partes, e sabe onde cada parte fica: o título, a página de um PDF ou as células de uma planilha. Uma pergunta, o trabalho de uma tarefa e uma IA conectada com **Mensagens** ativadas recebem a parte que responde à pergunta, não apenas o início.

Sua busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da área correspondente, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, enviado para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine. Uma falha na verificação de login do Google não remove uma cópia salva.

Arquivos que outras pessoas compartilham com você no OneDrive, arquivos em unidades compartilhadas, PDFs digitalizados e outros tipos de arquivo não são armazenados. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos que outras pessoas compartilham com você

A Microsoft deixará de mostrar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem e-mail não são detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento e somente enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Ela não consegue ler o texto de PDFs digitalizados.

Ela pode preparar uma resposta a um comentário. Como o Word não permite publicar respostas de fora do aplicativo, você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua aprovação.

Para usar a integração apenas para executar ações, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Um documento novo que ela cria na hora, quando a tarefa ou uma habilidade pede. Ele é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. O compartilhamento do documento ou o envio do link aguardam sua aprovação.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém o alterar nesse meio-tempo, nada é escrito e a tarefa avisa você. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e espera uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço após parágrafos. Um novo Google Doc recebe esse espaço automaticamente. **Revisar alterações** mostra cada mudança.

Quando escreve texto para a página de outra pessoa, como um item de lista ou artigo, ela primeiro lê os itens existentes e segue os mesmos títulos, partes, tamanho e tom. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta Google conectada ao Gmail e com acesso ao Drive também pode receber novos Google Docs. Se não houver uma conta adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, se sua Machine puder usá-lo.

Quando o documento não é a última etapa, como no caso de uma resposta com o link, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição é incluída ao conectar. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela pede

A Microsoft pede uma única autorização para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa autorização depois, o Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita a leitura e a edição dos seus arquivos.

Se a Microsoft não permitir a leitura, a integração não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede autorização para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Então, sua Machine:

- Lê um Google Doc vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada uma aguarda sua aprovação, como explicado acima.
- Cria documentos privados novos no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo usando uma conexão que consiga abri-lo e tenha permissão para alterá-lo.

Ela mantém o texto dos documentos que você escolheu para ela e dos documentos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Ela só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar outros documentos, precisaria de acesso a todo o seu Drive, algo que ela não solicita.

## Google Sheets e Slides

Se **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides** em Google Docs, pressione essa opção e permita o acesso a ambos. O Google pede autorização para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Então, sua Machine também lê um arquivo do Google Sheets ou Slides vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa:

- Em uma planilha, ela lê primeiro a guia ou as células vinculadas e, depois, as outras guias, até o limite de 2.000 células. Uma fórmula aparece como seu valor. Guias ocultas só são lidas quando são vinculadas ou solicitadas.
- Em apresentações, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois de ler esses arquivos, sua Machine também pode alterar um arquivo do Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será alterado e nada é escrito até você pressionar **Salvar**.

O Google só permite que ela altere os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas após a última linha ou uma guia nova. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa especifica isso.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém alterar essas células ou slides nesse meio-tempo, nada é escrito e a tarefa avisa você.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Para arquivos grandes, peça no chat a guia, as células ou os slides que você quer. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisa você. Um link do Google Drive funciona da mesma forma quando leva a um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um Google Doc novo em uma conta do Gmail conectada ali e que já tenha acesso ao Drive. **Documentos e arquivos** mostra essa conta como Google Docs. Ela também pode alterar um documento que criou ali para uma tarefa.

Se esse login já puder ler seu Drive, sua Machine também poderá ler seus Google Docs:

1. Abra **Conexões**, depois **Documentos e arquivos**.
2. Em Google Docs, pressione **Leia meus Google Docs** na conta desejada.

Não é necessário fazer outro login, e o Google não solicita nenhuma autorização nova. Se o botão não aparecer, esse login não pode ler seu Drive.

- Ela mantém o texto dos seus Docs, Sheets (a primeira guia) e Slides, inclusive os compartilhados com você, começando pelos mais recentes. Arquivos em unidades compartilhadas não são incluídos.
- Ela só lê esses arquivos. Não importa comentários, menções ou compartilhamentos, então nenhum deles vira uma tarefa.
- A área é Trabalho ou Pessoal, de acordo com a conta do Gmail de origem. Se você alterar uma, a outra também muda.
- Para parar, abra o Google Docs nessa conta, depois **Detalhes** e **Desconectar**. O Gmail continua conectado, e o que já foi importado permanece.
- Se você desconectar essa conta do Gmail, o Google Docs dela também será desconectado. Você receberá um aviso antes de confirmar.
- Um arquivo grande demais para o Google exportar fica de fora até ser alterado.

Ela também lê um arquivo do Google Sheets ou Slides vinculado a uma tarefa ou colado no chat dela, se esse login do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca solicita mais acesso ao Google e não altera esses arquivos. Se o Google negar o acesso, ative a API do Google Sheets ou Slides no projeto do Google dessa conta.

## Pessoas e projetos

A página de uma pessoa, organização ou projeto lista os **Documentos**, começando pelos mais recentes. Cada documento abre no aplicativo correspondente. Um anexo abre a mensagem em que chegou, e uma nota sem link abre aqui mesmo.

Documentos das suas mensagens, sem nenhum acesso adicional:

- Links para arquivos do Google Docs, Sheets, Slides e Drive, arquivos do OneDrive e SharePoint e páginas do Notion, Figma e Dropbox, em e-mails, chats e convites de reunião.
- Arquivos anexados a uma mensagem: PDF, Word, Excel, PowerPoint e outros. Imagens e logotipos não aparecem na lista.
- Arquivos compartilhados com você por e-mails enviados pelo próprio Google ou pela Microsoft, na página de quem os compartilhou.

Um documento fica na página de alguém quando essa pessoa o enviou a você ou quando você o enviou a ela e a, no máximo, outras quatro pessoas. Estar em Cc não conta, assim como newsletters, e-mails automáticos ou mensagens enviadas a mais de 20 pessoas. Os arquivos de uma reunião ficam na página de quem a organizou e também na dos participantes, se houver no máximo cinco.

Cada documento aparece uma vez, com quem o compartilhou por último e quando. Se suas mensagens não indicarem o nome do documento, você verá onde ele foi enviado, como **Em: Renovação do T1**. Se também não houver assunto, ele não aparece na lista.

Documentos que sua Machine mantém, como seus arquivos do Word, Google Docs escolhidos, páginas do [Notion](notion.md) e notas do [Obsidian](obsidian.md):

- Aparecem na página da pessoa proprietária do documento ou que o editou por último, e na página da organização dela.
- Aparecem na página de quem for o assunto do documento: o título ou os nomes das pastas identificam essa pessoa, ou o texto se refere repetidamente a ela. Só o primeiro nome não basta. Se duas pessoas tiverem o mesmo nome e o documento não indicar qual delas, ele não aparece na página de nenhuma das duas.
- Aparecem na página de um projeto quando as mensagens desse projeto têm um link para o Google Doc ou quando o documento tem o nome do projeto ou trata dele.

Isso não usa IA nem tem custo adicional. Depois de uma atualização, suas mensagens e notas antigas são lidas aos poucos, então pode levar algumas horas para preencher uma página.

A preparação de uma tarefa usa os documentos mantidos que pertencem às pessoas envolvidas ou que foram editados por elas, além dos documentos do projeto.

Só aparecem na lista documentos que você pode abrir. Um documento ou nota Pessoal nunca aparece em uma página de Trabalho, e um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe, e uma IA conectada não recebe essa lista.

## Trabalho ou pessoal

A integração segue a classificação Trabalho ou Pessoal da conexão, como acontece com o e-mail. Documentos de Trabalho podem aparecer no Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem nele.

## Remover a integração

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A integração para de ler. O que já foi importado permanece. Em uma Machine hospedada, **Remover ↗** abre a linha correspondente na página de configuração: pressione **Remover** ali.
