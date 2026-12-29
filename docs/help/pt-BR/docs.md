---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05cce4ed8faa4c7f
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é preciso conectar o Outlook. Para Google Docs, veja abaixo. Ela traz:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, guardado como conhecimento (veja abaixo).

A primeira sincronização considera os últimos 7 dias. Cada item é associado às pessoas e aos projetos do seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela guarda

Sua Machine guarda o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Não é preciso ativar nada.

- Do Microsoft OneDrive: os arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os documentos que ela criou. Ela não vê o restante do seu Drive. Com acesso a todo o seu Drive, ela vê todos os seus Google Docs, além das suas planilhas no Sheets (a primeira aba) e apresentações no Slides. No seu próprio computador, veja [Google Docs no seu próprio computador](docs.md#google-docs-on-your-own-computer).

Ela mantém esses documentos atualizados: uma edição é sincronizada quando o documento fica sem alterações por cerca de 15 minutos. Documentos mais antigos também são sincronizados, alguns por vez, depois da primeira sincronização.

Ela guarda documentos longos na íntegra, divididos em partes, e sabe onde cada parte fica: no título da seção, na página de um PDF ou nas células de uma planilha. Ao fazer uma pergunta, trabalhar em uma tarefa ou usar uma IA conectada com **Mensagens** ativadas, ela encontra a parte que responde à pergunta, não só o começo do documento.

Sua Busca encontra esses documentos. O trabalho em uma tarefa usa apenas documentos da área correspondente, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, vai para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine. Se uma verificação de login do Google falhar, uma cópia salva não será removida.

Arquivos compartilhados com você por outras pessoas no OneDrive, arquivos em drives compartilhados, PDFs digitalizados e outros tipos de arquivo não são guardados. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos compartilhados com você

A Microsoft deixará de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte o [Outlook](microsoft.md) também e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão nela abre o arquivo. Compartilhamentos ou menções sem e-mail não são detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento e somente enquanto trabalha na tarefa. Ela consegue ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Ela não pesquisa sites do SharePoint nem arquivos compartilhados com você. Também não consegue ler o texto de PDFs digitalizados.

Ela pode preparar uma resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo nem altera um documento sem sua aprovação.

Para usar a Machine apenas para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Um novo documento que ela cria na hora quando a tarefa ou uma habilidade pede. Ele é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link depende da sua aprovação. Se ainda houver algo a fazer, como enviar uma resposta com o link, a tarefa continua em andamento até isso também ficar pronto.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pede no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém tiver feito alterações nesse meio-tempo, nada será escrito e a tarefa avisará. Peça um novo rascunho.
- Em Falar, ela lê toda a alteração em voz alta e espera uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa informa o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço após os parágrafos. Um novo Google Doc recebe esse espaço automaticamente. **Revisar alterações** mostra cada alteração.

Quando escreve em uma página de outra pessoa, como um item de lista ou artigo, ela primeiro lê os itens que já estão lá e segue os títulos, as seções, o tamanho e o tom usados. Ela não consegue criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta daquela empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada para o Gmail com acesso ao Drive também pode receber novos Google Docs. Se nenhuma conta servir, a tarefa informa o que conectar para o Trabalho: Microsoft OneDrive ou Google Docs, onde sua Machine puder usá-lo.

Quando o documento não é a última etapa, como no caso de uma resposta com o link para ele, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição é ativada quando você conecta a conta. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione uma vez e aceite.

## O que ela pede

A Microsoft pede uma única autorização: para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa autorização mais tarde, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador conectado à sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede permissão para ver e editar os documentos que você indicar e criar novos. Não é preciso conectar o Gmail, e o acesso ao Gmail não muda.

Depois, sua Machine:

- Lê um Google Doc vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada uma aguarda sua aprovação, como explicado acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera o arquivo por meio de uma conexão que consiga abri-lo e tenha permissão para alterá-lo.

Ela guarda o texto dos documentos que você escolheu e dos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar mais, seria necessário ter acesso a todo o seu Drive, o que ela não pede.

## Google Sheets e Slides

Se em **Conexões** o Google Docs mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso a ambos. O Google pede permissão para que sua Machine veja seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê uma planilha ou apresentação do Slides vinculada às mensagens de uma tarefa ou colada no chat dela, somente enquanto trabalha nessa tarefa:

- Em uma planilha, ela lê primeiro a aba ou as células vinculadas e depois as outras abas, até 2.000 células. Uma fórmula é exibida como seu valor. Abas ocultas só são lidas quando são vinculadas ou quando alguém pede.
- Em apresentações do Slides, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine lê esses arquivos, ela também pode alterar uma planilha ou apresentação do Slides vinculada a uma tarefa ou colada no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será alterado e nada é escrito até você pressionar **Salvar**.

O Google só permite que ela altere os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma aba, linhas adicionadas depois da última linha ou uma nova aba. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pede.
- Em apresentações do Slides: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém tiver alterado essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Para um arquivo grande, peça no chat a aba, as células ou os slides que você quer. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisará. Um link do Google Drive funciona da mesma forma quando leva a um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um Google Doc em uma conta do Gmail que esteja conectada e já tenha acesso ao Drive. **Documentos e arquivos** mostra essa conta como Google Docs. Ela também pode alterar um documento que criou nessa conta para uma tarefa.

Se esse login já puder ler seu Drive, sua Machine também poderá ler seus Google Docs:

1. Abra **Conexões**, depois **Documentos e arquivos**.
2. Em Google Docs, pressione **Ler meus Google Docs** na conta desejada.

Não é preciso fazer outro login, e o Google não recebe uma nova solicitação de acesso. Se o botão não aparecer, esse login não pode ler seu Drive.

- Ela guarda o texto dos seus documentos do Docs, Sheets (a primeira aba) e Slides, inclusive os compartilhados com você, começando pelos mais recentes. Não inclui arquivos em drives compartilhados.
- Ela só lê esses arquivos. Não traz comentários, menções nem compartilhamentos, então nenhum deles vira uma tarefa.
- Os arquivos são classificados como Trabalho ou Pessoal, conforme a conta do Gmail de origem. Se você mudar a classificação de um, a do outro também muda.
- Para parar, abra o Google Docs nessa conta, depois **Detalhes** e **Desconectar**. O Gmail continua conectado, e o conteúdo que já chegou permanece.
- Se você desconectar essa conta do Gmail, o Google Docs dela também será desconectado. Você será avisado antes de confirmar.
- Um arquivo grande demais para ser exportado pelo Google fica de fora até ser alterado.

Ela também lê uma planilha ou apresentação do Slides vinculada a uma tarefa ou colada no chat dela, se esse login do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca pede mais acesso ao Google nem altera esses arquivos. Se o Google negar o acesso, ative a API do Google Sheets ou do Slides no projeto do Google dessa conta.

## Pessoas e projetos

A página de uma pessoa, organização ou projeto lista seus **Documentos**, começando pelos mais recentes. Cada documento abre no aplicativo correspondente. Um anexo abre a mensagem em que chegou, e uma nota sem link abre aqui mesmo.

Documentos das suas mensagens, sem precisar de nenhum acesso adicional:

- Links para arquivos do Google Docs, Sheets, Slides e Drive, arquivos do OneDrive e SharePoint e páginas do Notion, Figma e Dropbox, em e-mails, chats e convites para reuniões.
- Arquivos anexados a uma mensagem, como PDF, Word, Excel e PowerPoint. Imagens e logotipos não são listados.
- Arquivos compartilhados com você por e-mails enviados pelo próprio Google ou pela Microsoft, listados na página de quem compartilhou.

Um documento é associado a alguém quando essa pessoa o enviou para você ou quando você o enviou para ela e, no máximo, outras quatro pessoas. Estar em Cc não conta, nem boletins informativos, e-mails automáticos ou mensagens enviadas para mais de 20 pessoas. Os arquivos de uma reunião são associados a quem a organizou e a quem participou, se houver no máximo cinco participantes.

Cada documento aparece uma vez, com quem o compartilhou por último e quando. Se suas mensagens não informarem o nome do documento, você verá onde ele foi enviado, por exemplo, **Em: Renovação do T1**. Se também não houver assunto, ele não será listado.

Documentos guardados pela sua Machine, como seus arquivos do Word, os Google Docs escolhidos, páginas do [Notion](notion.md) e notas do [Obsidian](obsidian.md):

- Aparecem na página da pessoa que é dona do documento ou fez a última edição e na página da organização dela.
- Aparecem na página de quem é o assunto do documento: o título ou os nomes das pastas mencionam a pessoa, ou o texto volta a falar dela. Só o primeiro nome não basta. Se duas pessoas tiverem o mesmo nome e o documento não deixar claro de quem se trata, ele não aparece em nenhuma das páginas.
- Aparecem na página de um projeto quando as mensagens dele incluem um link para o Google Doc ou quando o documento tem o nome do projeto ou fala sobre ele.
- Também podem aparecer na página de um projeto sem mencioná-lo, quando isso estiver ativado na sua Machine: um documento relacionado às mensagens do projeto e que menciona alguém que participa dele, ou que esteja associado a um documento que já aparece lá, como outro arquivo na mesma pasta. Ela informa por que o documento aparece, e **Tirar** remove o documento de vez. Isso não encontra tudo: muitos documentos continuam de fora, principalmente os que não mencionam ninguém do projeto.

Isso não usa IA nem tem custo adicional. Depois de uma atualização, suas mensagens e notas antigas são lidas aos poucos, então uma página pode levar algumas horas para ficar completa.

Na preparação de uma tarefa, são usados os documentos guardados que pertencem às pessoas envolvidas ou que foram editados por elas, além dos documentos do projeto.

Só são listados documentos que você consegue abrir. Um documento ou nota Pessoal nunca aparece em uma página de Trabalho, e um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe, e uma IA conectada não recebe essa lista.

## Trabalho ou pessoal

A classificação segue a conexão, como acontece com o e-mail: Trabalho ou Pessoal. Documentos de Trabalho podem aparecer no Graph da sua equipe, conforme suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem lá.

## Remover

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A leitura será interrompida. O que já foi trazido permanece. Em uma Machine hospedada, **Remover ↗** abre a conexão na página de configuração: pressione **Remover** lá.
