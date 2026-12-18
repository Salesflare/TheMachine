---
title: Configurações
area: settings
summary: Onde encontrar cada configuração, do modo claro à segurança e à sua conta.
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
Abra **Configurações** pela engrenagem no topo. Estas são as abas:

- **Conta**: **Seus endereços** (os que contam como seus) e **Sair**, no topo. Em uma Machine hospedada, também ficam aqui seu plano, faturas, backups, Fleet, amigos, acesso e dados, além de **Cancelar plano** e **Excluir conta** no fim da página. Em uma Machine no seu próprio computador, conectada à Network: seu Fleet, nome de usuário, amigos e acesso, cada um com um link que abre essa parte da sua conta (faça login por lá), e **Excluir conta** no fim da página. Se ainda não estiver conectada: **Entrar na Network**, no topo. Consulte [Planos e cobrança](plans-and-billing.md).
- **Geral**: idioma e região, este dispositivo, entrada por voz, o navegador da sua Machine, seu Fleet, exportação e importação, e a versão em execução. Sem a aba Conta, **Entrar na Network** fica no fim.
- **Segurança**: Padrão ou Cauteloso. Consulte [Níveis de segurança](security-levels.md). **Acesso de suporte** também aparece enquanto estiver ativado: consulte [Fale com o suporte](get-support.md#support-access).
- **Atividade**: tudo o que a The Machine fez por você, começando pelo mais recente. Consulte [Atividade](activity.md).
- **Notificações**: o que chega até você e onde, além do seu horário de trabalho. Consulte [Notificações](notifications.md) e [Horário de trabalho](work-hours.md).
- **Escrita**: assinaturas e seu estilo de escrita. Consulte [Escrita](writing.md).
- **Apps**: os apps da The Machine para seu celular e computador, seguidos por Claude, ChatGPT e outras IAs que você conectou, e o que cada uma pode fazer. No computador, a lista inclui o app para Windows, Mac e Linux, com **Baixar** para Windows e Linux e a **Mac App Store** para Mac, além de indicar o app para **Este computador**. Consulte [O app para celular](mobile-app.md), [O app para computador](desktop-app.md) e [Conecte outras IAs](ai-connections.md).
- **Modelo**: a IA que lê e escreve rascunhos para você, e os limites dela. Consulte [Modelo](model.md). Também há **Codex e Claude Code**: consulte [Passar uma tarefa para Claude Code ou Codex](hand-to-agent.md). E **Busca por significado**, abaixo.

Uma aba sem conteúdo fica oculta.

## Geral

- **Idioma e região**: sua **Região** define como datas, horários e números aparecem (24 de out. ou 24 out.). **Formato de hora** escolhe entre 12 horas (2:05 PM) e 24 horas (14:05). As tarefas, o Telegram, o resumo e as mensagens do Fleet seguem essas configurações. Uma Machine hospedada começa com o fuso horário escolhido no cadastro.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. O idioma inicial é o do seu navegador. O painel, a Ajuda, as notificações, o Telegram, o resumo semanal e as tarefas que sua Machine escreve mudam assim que você escolhe outro idioma. Os textos mais antigos não mudam. Seus colegas recebem perguntas do Fleet e da Família no idioma deles, e os rascunhos para outras pessoas continuam no idioma da conversa.
- **Este dispositivo**: **Instalar app**, **Notificações** com **Enviar um teste** e **Modo claro**, apenas para este navegador ou celular. Consulte [Instalar o app e ativar notificações](phone-app.md). No [Omarchy](omarchy.md), também há **Tema do Omarchy**. De meados de dezembro ao início de janeiro, **Visual de fim de ano** desativa a neve e o chapéu do robô.
- **Entrada por voz**: como sua fala vira texto e qual voz o recurso Talk live usa. Consulte [Entrada por voz](voice-input.md) e [Converse ao vivo](talk-live.md).
- **Abrir o navegador da Machine ↗**: o navegador que sua Machine usa para sites como o LinkedIn.
- **Regras do Fleet**: consulte [Regras de compartilhamento](sharing-rules.md).
- **Exportar**:
  - **Tudo**: tudo o que sua Machine sabe, em um arquivo criptografado, para transferir ou guardar, e **Importar** para trazer um arquivo. Consulte [Transferir para outro computador](moving.md).
  - **Conhecimento para outra IA**: o que sua Machine aprendeu, em arquivos que qualquer IA consegue ler. Consulte [Conhecimento para outra IA](knowledge-export.md).

## Versão

A versão em execução na sua Machine. As atualizações são instaladas automaticamente. Quando uma versão mais recente fica disponível em uma Machine hospedada, **Atualizar agora** instala a atualização na hora. O processo leva alguns minutos, e seus dados são mantidos.

No seu próprio computador, uma tarefa noturna instala cada nova versão assinada no Linux, Windows e macOS. Uma tarefa avisa se a atualização falhar ou ficar uma semana atrasada. Consulte [Execute sua Machine no seu próprio computador](self-hosted-setup.md).

## Busca por significado

Em **Configurações**, **Modelo**. A busca encontra e-mails, mensagens e notas pelo assunto, não apenas pelas palavras usadas. Em uma Machine hospedada, uma pequena IA na própria Machine faz a busca, sem enviar nada para lugar nenhum. O recurso é ativado a partir de 8 GB de memória. Com 4 GB, ative-o pelo botão. Ele usa cerca de meio gigabyte, então uma Machine ocupada pode ficar mais lenta. Com o recurso desativado, a preparação de uma tarefa ainda procura mensagens relacionadas pelas palavras.

No seu próprio computador, esse recurso é o bloco `embeddings` em `config.json`. Reinicie a Machine depois de fazer uma alteração.

## Nesta Machine

Quando sua Machine funciona no seu próprio computador, algumas tarefas são feitas lá, em um terminal:

- O arquivo de configurações, `config.json`: todas as configurações em um só lugar. Reinicie a Machine depois de fazer uma alteração.
- `assistant connect`: adicione uma fonte, como `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off`: mensagens no Telegram. Consulte [Telegram](telegram.md).
- `assistant doctor`: verifica tudo e mostra uma solução para cada problema.

## Seus endereços

Todos os seus endereços encontrados pela Machine: suas contas, aliases do Gmail ou Outlook, seu calendário e seus perfis do Slack e Intercom. E-mails e reuniões de qualquer um deles contam como seus. **Remover** os que não são seus.

Um endereço compartilhado, como info@ ou um Grupo do Google, nunca conta por si só. Se a Machine não tiver certeza sobre um endereço, ele fica em **Talvez seus**. Escolha uma opção:

- **Meu: só eu respondo**: o endereço conta como seu. E-mails enviados para ele podem virar tarefas.
- **Da equipe: outros também respondem**: o endereço não é seu. E-mails enviados apenas para ele não geram tarefas nem rascunhos para você. Mesmo assim, ajudam a completar o Graph.
- **Não é meu**: o endereço não contará como seu.

Escolha com base em quem responde pelo endereço hoje. Uma caixa de entrada da equipe, como support@, pertence à equipe. Um endereço como partnerships@, que só você responde, é seu. Mude a opção quando outras pessoas também começarem a responder.

**Mudar** na linha do endereço permite trocar a opção depois. Seu próprio endereço de acesso é sempre seu.

### Domínios da sua empresa

Os domínios dos seus próprios endereços contam como domínios da sua empresa. Você também usa outro, como acme.co além de acme.com? Digite-o em **Domínios da sua empresa** e pressione **Adicionar**.

As pessoas desses domínios passam a ser colegas, nunca clientes: as conversas delas ficam fora do Graph da equipe, e nenhuma organização é criada para elas. **Remover** tira o domínio da lista. Não é possível adicionar domínios de e-mail gratuitos, como gmail.com.

Um alias seu do Gmail também pode aparecer no campo **From** de um rascunho, se o Gmail confirmar que você pode enviar mensagens por ele. Consulte [Gmail](gmail.md#what-it-can-send).
