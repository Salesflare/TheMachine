---
title: Configurações
area: settings
summary: Onde encontrar cada configuração, do modo claro à segurança e à sua conta.
covers: settings:general
code: dashboard.html
order: 1
translated: c9e8722fba2d64e1
---
Abra **Configurações** pela engrenagem na parte superior. As abas:

- **Conta**: **Seus endereços** (os que são considerados seus) e **Sair**, na parte superior. Em uma Machine hospedada, também ficam seu plano, faturas, backups, Fleet, amigos, acesso à conta e dados, com **Cancelar plano** e **Excluir conta** na parte inferior. Em uma Machine no seu próprio computador, conectada à Network: seu Fleet, nome de usuário, amigos e acesso à conta, cada um com um link que abre essa parte da sua conta (faça login por lá), e **Excluir conta** na parte inferior. Se ainda não estiver conectada: **Entrar na Network**, na parte superior. Veja [Planos e cobrança](plans-and-billing.md).
- **Geral**: idioma e região, este dispositivo, entrada por voz, navegador da sua Machine, seu Fleet, exportação e importação, e a versão em uso. Sem a aba Conta, **Entrar na Network** fica no final.
- **Segurança**: Padrão ou Cauteloso. Veja [Níveis de segurança](security-levels.md). Também há **Acesso de suporte** enquanto estiver ativado: veja [Fale com o suporte](get-support.md#support-access).
- **Atividade**: tudo o que a The Machine fez por você, começando pelo mais recente. Veja [Atividade](activity.md).
- **Notificações**: o que chega até você e onde, além do seu horário de trabalho. Veja [Notificações](notifications.md) e [Horário de trabalho](work-hours.md).
- **Escrita**: assinaturas e seu jeito de escrever. Veja [Escrita](writing.md).
- **Habilidades**: instruções que sua Machine segue. Veja [Habilidades](skills.md).
- **Apps**: os apps da The Machine para seu celular e computador, depois Claude, ChatGPT e outras IAs que você conectou, e o que cada uma pode fazer. No computador, aparecem os apps para Windows, Mac e Linux, com **Baixar** para Windows e Linux e a **Mac App Store** para Mac, além da indicação de qual é para **Este computador**. Veja [O app para celular](mobile-app.md), [O app para computador](desktop-app.md) e [Conecte outras IAs](ai-connections.md).
- **Modelo**: a IA que lê e escreve rascunhos para você, e seus limites. Veja [Modelo](model.md). Também há **Codex e Claude Code**: veja [Passar uma tarefa para Claude Code ou Codex](hand-to-agent.md). E **Busca por significado**, mais abaixo.

Uma aba sem conteúdo fica oculta.

## Geral

- **Idioma e região**: sua **Região** define como datas, horários e números aparecem (24 de out. ou 24 out.). **Formato de hora** define o formato de 12 horas (2:05 PM) ou 24 horas (14:05). Tarefas, Telegram, o resumo e as mensagens do Fleet seguem essas duas configurações. Uma Machine hospedada usa o fuso horário escolhido no cadastro.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. A configuração inicial usa o idioma do navegador. O painel, a Ajuda, as notificações, o Telegram, o resumo semanal e as tarefas escritas pela sua Machine mudam assim que você escolhe um idioma. Os textos antigos permanecem como estavam. As perguntas do Fleet e da Família aparecem no idioma de cada pessoa da equipe, e os rascunhos para outras pessoas permanecem no idioma da conversa.
- **Este dispositivo**: **Instalar app**, **Notificações** com **Enviar um teste** e **Modo claro**, somente para este navegador ou celular. Veja [Instalar o app e ativar notificações](phone-app.md). No [Omarchy](omarchy.md), também há **Tema do Omarchy**.
- **Entrada por voz**: como o que você diz vira texto e qual voz é usada no Talk ao vivo. Veja [Entrada por voz](voice-input.md) e [Converse ao vivo](talk-live.md).
- **Abrir o navegador da Machine ↗**: o navegador que sua Machine usa para sites como o LinkedIn.
- **Regras do Fleet**: veja [Regras de compartilhamento](sharing-rules.md).
- **Exportar**:
  - **Tudo**: tudo o que sua Machine sabe em um único arquivo criptografado, para transferir ou guardar, e **Importar** para importar um arquivo. Veja [Transferir para outro computador](moving.md).
  - **Conhecimento para outra IA**: o que sua Machine aprendeu, em arquivos que qualquer IA pode ler. Veja [Conhecimento para outra IA](knowledge-export.md).

## Versão

A versão em uso na sua Machine. As atualizações são instaladas automaticamente. Quando uma versão mais recente fica disponível em uma Machine hospedada, **Atualizar agora** instala a atualização na hora. Isso leva alguns minutos, e seus dados são mantidos.

No seu próprio computador, uma tarefa noturna instala cada nova versão assinada no Linux, Windows e macOS. Uma tarefa avisa se uma atualização falhar ou ficar uma semana atrasada. Veja [Execute sua Machine no seu próprio computador](self-hosted-setup.md).

## Busca por significado

Em **Configurações**, **Modelo**. Ela encontra e-mails, mensagens e notas pelo assunto, não apenas pelas palavras usadas. Em uma Machine hospedada, uma IA pequena faz isso na própria Machine, sem enviar nada para lugar nenhum. O recurso fica ativado a partir de 8 GB de memória. Com 4 GB, ative-o pela chave. Ele usa cerca de meio gigabyte, então uma Machine ocupada pode ficar mais lenta. Com o recurso desativado, a preparação de uma tarefa ainda procura mensagens relacionadas pelas palavras.

No seu próprio computador, fica no bloco `embeddings` em `config.json`. Reinicie a Machine depois de fazer uma alteração.

## Nesta Machine

Quando sua Machine roda no seu próprio computador, algumas coisas são feitas nele, em um terminal:

- O arquivo de configurações, `config.json`: todas as configurações em um só lugar. Reinicie a Machine depois de fazer uma alteração.
- `assistant connect`: adicione uma fonte, como `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off`: mensagens no Telegram. Veja [Telegram](telegram.md).
- `assistant doctor`: verifica tudo e mostra uma correção para cada problema.

## Seus endereços

Todos os seus endereços encontrados pela Machine: suas contas, aliases do Gmail ou Outlook, seu calendário e seus perfis no Slack e no Intercom. E-mails e reuniões de qualquer um deles são considerados seus. **Remover** um endereço que não seja seu.

Um endereço compartilhado, como info@ ou um Grupo do Google, nunca é considerado seu por conta própria. Um endereço sobre o qual a Machine não tem certeza fica em **Talvez seus**. Escolha uma opção:

- **Meu: só eu respondo**: o endereço é considerado seu. E-mails enviados para ele podem virar suas tarefas.
- **Da equipe: outros também respondem**: o endereço não é considerado seu. E-mails enviados somente para ele não geram tarefas nem rascunhos para você. Ainda assim, ajudam a preencher o Graph da equipe.
- **Não é meu**: o endereço não será considerado seu.

Escolha de acordo com quem responde hoje. Uma caixa de entrada da equipe, como suporte@, pertence à equipe. Um endereço como parcerias@, ao qual só você responde, é seu. Mude a opção quando outras pessoas também começarem a responder.

**Mudar** na linha do endereço permite alterar essa opção depois. Seu endereço de acesso à conta é sempre considerado seu.

### Domínios da sua empresa

Os domínios dos seus próprios endereços são considerados domínios da sua empresa. Você também usa outro, como acme.co além de acme.com? Digite-o em **Domínios da sua empresa** e pressione **Adicionar**.

As pessoas desses domínios passam a ser colegas, nunca clientes: as conversas delas não entram no Graph da equipe, e nenhuma organização é criada para esse domínio. **Remover** exclui o domínio da lista. Não é possível adicionar domínios de e-mail gratuitos, como gmail.com.

Um alias seu do Gmail também pode ser o **De** de um rascunho, quando o Gmail confirma que você pode enviar usando esse endereço. Veja [Gmail](gmail.md#what-it-can-send).
