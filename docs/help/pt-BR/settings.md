---
title: Configurações
area: settings
summary: Onde encontrar cada configuração, do modo claro à segurança e à sua conta.
covers: settings:general
code: dashboard.html
order: 1
translated: 849b22af0209212d
---
Abra **Configurações** pela engrenagem na parte superior. As abas:

- **Conta**: **Seus endereços** (os que são considerados seus) e **Sair**, na parte superior. Em uma Machine hospedada, também seu plano, faturas, backups, Fleet, amigos, acesso e dados, com **Cancelar plano** e **Excluir conta** lá no fim. Em uma Machine no seu próprio computador, pareada à Network: seu Fleet, nome de usuário, amigos e acesso, cada um com um link que abre essa parte da sua conta (faça login por lá), e **Excluir conta** no fim. Se ainda não estiver pareada: **Entrar na Network**, na parte superior. Veja [Planos e cobrança](plans-and-billing.md).
- **Geral**: idioma e região, este dispositivo, entrada por voz, o navegador da sua Machine, seu Fleet, exportação e importação, e a versão em execução. Sem a aba Conta, **Entrar na Network** fica no fim.
- **Segurança**: Padrão ou Cauteloso. Veja [Níveis de segurança](security-levels.md). Também **Acesso de suporte**, enquanto estiver ativado: veja [Fale com o suporte](get-support.md#support-access).
- **Atividade**: tudo o que The Machine fez por você, começando pelo mais recente. Veja [Atividade](activity.md).
- **Notificações**: o que chega até você e onde, além do seu horário de trabalho. Veja [Notificações](notifications.md) e [Horário de trabalho](work-hours.md).
- **Escrita**: assinaturas e seu jeito de escrever. Veja [Escrita](writing.md).
- **Apps**: os apps de The Machine para seu celular e computador, depois Claude, ChatGPT e outras IAs que você conectou, e o que cada uma pode fazer. No computador, a lista mostra o app para Windows, Mac e Linux, com **Baixar** para Windows e Linux e a **Mac App Store** para Mac, e indica o app para **Este computador**. Veja [O app para celular](mobile-app.md), [O app para computador](desktop-app.md) e [Conecte outras IAs](ai-connections.md).
- **Modelo**: a IA que lê e escreve rascunhos para você, e os limites dela. Veja [Modelo](model.md). Também **Codex e Claude Code**: veja [Passar uma tarefa para Claude Code ou Codex](hand-to-agent.md). E **Busca por significado**, abaixo.

Uma aba sem conteúdo fica oculta.

## Geral

- **Idioma e região**: sua **Região** define como datas, horas e números aparecem (24 de out. ou 24 out.). **Formato de hora** define o formato de 12 horas (2:05 PM) ou 24 horas (14:05). As tarefas, o Telegram, o resumo e as mensagens do Fleet seguem essas duas configurações. Uma Machine hospedada usa o fuso horário escolhido durante o cadastro.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. A configuração inicial é o idioma do seu navegador. O painel, a Ajuda, as notificações, o Telegram, o resumo semanal e as tarefas que sua Machine escreve mudam assim que você escolhe outro idioma. Os textos mais antigos não mudam. Seus colegas recebem as perguntas do Fleet e da Família no próprio idioma, e os rascunhos para outras pessoas continuam no idioma da conversa.
- **Este dispositivo**: **Instalar app**, **Notificações** com **Enviar um teste**, e **Modo claro**, apenas neste navegador ou celular. Veja [Instalar o app e ativar notificações](phone-app.md). No [Omarchy](omarchy.md), também há **Tema do Omarchy**. De meados de dezembro ao início de janeiro, **Visual de fim de ano** desativa a neve e o chapéu do robô.
- **Entrada por voz**: como sua fala vira texto e qual voz é usada no Talk ao vivo. Veja [Entrada por voz](voice-input.md) e [Conversar ao vivo](talk-live.md).
- **Abrir o navegador da Machine ↗**: o navegador que sua Machine usa para sites como o LinkedIn.
- **Regras do Fleet**: veja [Regras de compartilhamento](sharing-rules.md).
- **Exportar**:
  - **Tudo**: tudo o que sua Machine sabe em um arquivo criptografado, para transferir ou guardar, e **Importar** para importar um arquivo. Veja [Transferir para outro computador](moving.md).
  - **Conhecimento para outra IA**: o que sua Machine aprendeu, em arquivos que qualquer IA pode ler. Veja [Conhecimento para outra IA](knowledge-export.md).

## Versão

A versão que sua Machine está executando. As atualizações são instaladas automaticamente. Quando uma versão mais recente fica disponível em uma Machine hospedada, **Atualizar agora** instala a atualização na hora. O processo leva alguns minutos, e seus dados são mantidos. **Código-fonte** abre o código da versão em execução.

No seu próprio computador, uma tarefa agendada instala cada nova versão assinada no Linux, Windows e macOS. Uma tarefa informa se uma atualização falhar ou ficar uma semana atrasada. Veja [Execute sua Machine no seu próprio computador](self-hosted-setup.md).

## Busca por significado

Em **Configurações**, **Modelo**. A busca encontra e-mails, mensagens e notas pelo assunto, não apenas pelas palavras usadas. Em uma Machine hospedada, uma IA pequena faz isso na própria Machine, sem enviar nada para outro lugar. O recurso fica ativado a partir de 8 GB de memória. Com 4 GB, ative-o pela opção correspondente. Ele usa cerca de meio gigabyte, então uma Machine ocupada pode ficar mais lenta. Com o recurso desativado, a preparação de uma tarefa ainda procura mensagens relacionadas por palavras.

No seu próprio computador, essa opção fica no bloco `embeddings` em `config.json`. Reinicie a Machine depois de alterar a configuração.

## Nesta Machine

Quando sua Machine roda no seu próprio computador, algumas tarefas são feitas lá, em um terminal:

- O arquivo de configurações, `config.json`: todas as configurações em um só lugar. Reinicie a Machine depois de fazer uma alteração.
- `assistant connect`: adicione uma fonte, como `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off`: mensagens no Telegram. Veja [Telegram](telegram.md).
- `assistant doctor`: verifica tudo e mostra uma correção para cada problema.

## Seus endereços

Todos os seus endereços encontrados pela Machine: suas contas, aliases do Gmail ou Outlook, seu calendário e seus perfis no Slack e no Intercom. E-mails e reuniões de qualquer um deles são considerados seus. Use **Remover** nos endereços que não são seus.

Um endereço compartilhado, como info@ ou um Grupo do Google, nunca é considerado seu automaticamente. Os endereços sobre os quais a Machine não tem certeza ficam em **Talvez seus**. Escolha uma opção:

- **Meu: só eu respondo**: o endereço é considerado seu. E-mails enviados para ele podem virar suas tarefas.
- **Da equipe: outros também respondem**: o endereço não é considerado seu. E-mails enviados apenas para ele não geram tarefas nem rascunhos para você. Mesmo assim, ajudam a preencher o Graph.
- **Não é meu**: o endereço não será considerado seu.

Escolha com base em quem responde por esse endereço hoje. Uma caixa de entrada da equipe, como support@, pertence à equipe. Um endereço como partnerships@, ao qual só você responde, é seu. Altere a opção quando outras pessoas também começarem a responder.

Use **Mudar** na linha do endereço para alterar essa opção mais tarde. Seu próprio endereço de acesso é sempre considerado seu.

### Domínios da sua empresa

Os domínios dos seus próprios endereços são considerados da sua empresa. Você também usa outro, como acme.co além de acme.com? Digite-o em **Domínios da sua empresa** e pressione **Adicionar**.

A partir daí, as pessoas desses domínios são consideradas colegas, nunca clientes: as conversas delas não aparecem no Graph da equipe, e nenhuma organização é criada para elas. Use **Remover** para excluir um domínio. Não é possível adicionar domínios de e-mail gratuitos, como gmail.com.

Um alias seu do Gmail também pode aparecer como **De** em um rascunho, quando o Gmail confirma que você pode enviar mensagens por esse endereço. Veja [Gmail](gmail.md#what-it-can-send).
