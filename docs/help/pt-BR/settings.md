---
title: Configurações
area: settings
summary: Onde encontrar cada configuração, do modo claro à segurança e à sua conta.
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
Abra **Configurações** pela engrenagem no alto. As abas:

- **Conta**: **Seus endereços** (os que contam como seus) e **Sair**, no alto. Em uma Machine hospedada, também seu plano, faturas, backups, Fleet, amigos, acesso e dados, com **Cancelar plano** e **Excluir conta** no fim da página. Em uma Machine no seu próprio computador, conectada à Network: seu Fleet, nome de usuário, amigos e acesso, cada um com um link que abre essa parte da sua conta (faça login por lá), e **Excluir conta** no fim da página. Se ainda não estiver conectada: **Entrar na Network**, no alto. Veja [Planos e cobrança](plans-and-billing.md).
- **Geral**: idioma e região, este dispositivo, entrada por voz, o navegador da sua Machine, seu Fleet, exportação e importação, e a versão instalada. Sem a aba Conta, **Entrar na Network** aparece no fim.
- **Segurança**: Padrão ou Cuidadoso. Veja [Níveis de segurança](security-levels.md). Também há **Acesso de suporte** enquanto estiver ativado: veja [Fale com o suporte](get-support.md#support-access).
- **Atividade**: tudo o que The Machine fez por você, da atividade mais recente à mais antiga. Veja [Atividade](activity.md).
- **Notificações**: o que chega até você e onde, além do seu horário de trabalho. Veja [Notificações](notifications.md) e [Horário de trabalho](work-hours.md).
- **Escrita**: assinaturas e seu jeito de escrever. Veja [Escrita](writing.md).
- **Habilidades**: instruções que sua Machine segue. Veja [Habilidades](skills.md).
- **Apps**: os apps da The Machine para seu celular e computador, depois Claude, ChatGPT e outras IAs que você conectou, e o que cada uma pode fazer. No computador, a lista inclui o app para Windows, Mac e Linux, com **Baixar** para Windows e Linux e a **Mac App Store** para Mac, além de indicar qual é para **Este computador**. Veja [O app para celular](mobile-app.md), [O app para computador](desktop-app.md) e [Conecte outras IAs](ai-connections.md).
- **Modelo**: a IA que lê e escreve rascunhos para você, e seus limites. Veja [Modelo](model.md). Também há **Codex e Claude Code**: veja [Passar uma tarefa para Claude Code ou Codex](hand-to-agent.md). E **Busca por significado**, abaixo.

Uma aba sem conteúdo fica oculta.

## Geral

- **Idioma e região**: sua **Região** define como datas, horários e números são exibidos (24 de out. ou 24 out.). **Formato de hora** escolhe entre 12 horas (2:05 PM) e 24 horas (14:05). As tarefas, mensagens do Telegram, o resumo e as mensagens do Fleet seguem essas duas configurações. Uma Machine hospedada começa com o fuso horário escolhido no cadastro.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. O idioma inicial é o do navegador. O painel, a Ajuda, as notificações, o Telegram, o resumo semanal e as tarefas escritas pela sua Machine mudam assim que você escolhe outro idioma. Os textos antigos permanecem como estavam. Seus colegas recebem perguntas do Fleet e da Família no idioma deles, e os rascunhos para outras pessoas continuam no idioma da conversa.
- **Este dispositivo**: **Instalar app**, **Notificações** com **Enviar um teste** e **Modo claro**, apenas neste navegador ou celular. Veja [Instalar o app e ativar notificações](phone-app.md). No [Omarchy](omarchy.md), também há **Tema do Omarchy**. De meados de dezembro ao início de janeiro, **Visual de fim de ano** desativa a neve e o chapéu do robô.
- **Entrada por voz**: como o que você diz vira texto e qual voz é usada no Talk ao vivo. Veja [Entrada por voz](voice-input.md) e [Converse ao vivo](talk-live.md).
- **Abrir o navegador da Machine ↗**: o navegador que sua Machine usa em sites como o LinkedIn.
- **Regras do Fleet**: veja [Regras de compartilhamento](sharing-rules.md).
- **Exportar**:
  - **Tudo**: tudo o que sua Machine sabe em um arquivo criptografado, para transferir ou guardar, e **Importar** para importar um arquivo. Veja [Transferir para outro computador](moving.md).
  - **Conhecimento para outra IA**: o que sua Machine aprendeu, em arquivos que qualquer IA pode ler. Veja [Conhecimento para outra IA](knowledge-export.md).

## Versão

A versão que sua Machine está usando. As atualizações são instaladas automaticamente. Quando uma versão mais recente estiver pronta em uma Machine hospedada, **Atualizar agora** instala a atualização na hora. Isso leva alguns minutos, e seus dados permanecem intactos.

No seu próprio computador, uma tarefa noturna instala cada nova versão assinada no Linux, Windows e macOS. Uma tarefa avisa se uma atualização falhar ou ficar uma semana atrasada. Veja [Execute sua Machine no seu próprio computador](self-hosted-setup.md).

## Busca por significado

Em **Configurações**, **Modelo**. A busca encontra e-mails, mensagens e notas pelo assunto, não apenas pelas palavras usadas. Em uma Machine hospedada, uma IA pequena faz isso na própria Machine, sem enviar nada para outro lugar. O recurso fica ativado a partir de 8 GB de memória. Com 4 GB, ative-o pelo botão. Ele usa cerca de meio gigabyte, então uma Machine ocupada pode ficar mais lenta. Com o recurso desativado, a preparação de uma tarefa ainda procura mensagens relacionadas, usando palavras.

No seu próprio computador, essa opção fica no bloco `embeddings` de `config.json`. Reinicie a Machine depois de alterar a configuração.

## Nesta Machine

Quando sua Machine roda no seu próprio computador, algumas tarefas são feitas por lá, em um terminal:

- O arquivo de configurações, `config.json`: todas as configurações em um só lugar. Reinicie a Machine depois de fazer uma alteração.
- `assistant connect`: adicione uma fonte, como `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off`: mensagens no Telegram. Veja [Telegram](telegram.md).
- `assistant doctor`: verifica tudo e mostra como corrigir cada problema.

## Seus endereços

Todos os seus endereços encontrados pela Machine: suas contas, aliases do Gmail ou Outlook, seu calendário e seus perfis do Slack e do Intercom. E-mails e reuniões de qualquer um deles contam como seus. Use **Remover** nos endereços que não são seus.

Um endereço compartilhado, como info@ ou um Grupo do Google, nunca conta por si só. Um endereço sobre o qual a Machine não tem certeza fica em **Talvez seus**. Escolha uma opção:

- **Meu: só eu respondo**: o endereço conta como seu. E-mails enviados para ele podem virar suas tarefas.
- **Da equipe: outros também respondem**: o endereço não é seu. E-mails enviados somente para ele não criam tarefas nem rascunhos para você. Mesmo assim, ajudam a preencher o Graph.
- **Não é meu**: o endereço não conta como seu.

Escolha de acordo com quem responde hoje. Uma caixa de entrada da equipe, como support@, é da equipe. Um endereço como partnerships@, que só você responde, é seu. Mude a opção quando outras pessoas também começarem a responder.

**Mudar** na linha do endereço permite alterar a opção depois. Seu endereço de acesso é sempre seu.

### Domínios da sua empresa

Os domínios dos seus próprios endereços contam como domínios da sua empresa. Usa outro também, como acme.co além de acme.com? Digite-o em **Domínios da sua empresa** e pressione **Adicionar**.

As pessoas desses domínios passam a ser colegas, nunca clientes: as conversas delas ficam fora do Graph da equipe, e nenhuma organização é criada para elas. Use **Remover** para excluir um domínio. Não é possível adicionar domínios de e-mail gratuitos, como gmail.com.

Um alias seu do Gmail também pode aparecer como **De** em um rascunho, quando o Gmail confirma que você pode enviar mensagens usando esse alias. Veja [Gmail](gmail.md#what-it-can-send).
