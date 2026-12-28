---
title: Configurações
area: settings
summary: Onde encontrar cada configuração, do modo claro à segurança e à sua conta.
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
Abra **Configurações** pela engrenagem no topo. Estas são as abas:

- **Conta**: **Seus endereços** (os que contam como seus) e **Sair**, no topo. Em uma Machine hospedada, você também encontra seu plano, faturas, backups, Fleet, amigos, acesso e dados, com **Cancelar plano** e **Excluir conta** no final da página. Em uma Machine no seu próprio computador, pareada com a Network: Fleet, nome de usuário, amigos e acesso, cada um com um link que abre essa parte da sua conta (acesse por lá), e **Excluir conta** no final. Se ainda não estiver pareada: **Entrar na Network**, no topo. Veja [Planos e cobrança](plans-and-billing.md).
- **Geral**: idioma e região, este dispositivo, entrada por voz, navegador da sua Machine, Fleet, exportação e importação, além da versão em execução. Se a aba **Conta** não aparecer, **Entrar na Network** fica no final.
- **Segurança**: Padrão ou Cuidadoso. Veja [Níveis de segurança](security-levels.md). Também há **Acesso de suporte** enquanto estiver ativado: veja [Fale com o suporte](get-support.md#support-access).
- **Atividade**: tudo o que a The Machine fez por você, começando pelo mais recente. Veja [Atividade](activity.md).
- **Notificações**: o que chega até você e onde, além do seu horário de trabalho. Veja [Notificações](notifications.md) e [Horário de trabalho](work-hours.md).
- **Escrita**: assinaturas e seu jeito de escrever. Veja [Escrita](writing.md).
- **Apps**: os apps da The Machine para celular e computador, depois Claude, ChatGPT e outras IAs que você conectou, e o que cada uma pode fazer. No computador, a lista inclui o app para Windows, Mac e Linux, com **Baixar** para Windows e Linux e a **Mac App Store** para Mac. O app deste computador aparece marcado como **Este computador**. Veja [O app para celular](mobile-app.md), [O app para computador](desktop-app.md) e [Conectar outras IAs](ai-connections.md).
- **Modelo**: a IA que lê e escreve rascunhos para você, e os limites dela. Veja [Modelo](model.md). Também há **Codex e Claude Code**: veja [Passe para Claude Code ou Codex](hand-to-agent.md). E **Busca por significado**, mais abaixo.

Uma aba sem conteúdo fica oculta.

## Geral

- **Idioma e região**: sua **Região** define como datas, horários e números aparecem (out. 24 ou 24 out.). **Formato de hora** define o formato de 12 horas (2:05 PM) ou 24 horas (14:05). As tarefas, o Telegram, o resumo e as mensagens do Fleet seguem essas duas configurações. Uma Machine hospedada usa inicialmente o fuso horário escolhido no cadastro.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. A configuração inicial usa o idioma do navegador. O painel, a Ajuda, as notificações, o Telegram, o resumo semanal e as tarefas escritas pela sua Machine mudam assim que você escolhe outro idioma. Os textos antigos não mudam. As perguntas do Fleet e da Família aparecem no idioma de cada integrante da equipe, e os rascunhos para outras pessoas continuam no idioma da conversa.
- **Este dispositivo**: **Instalar app**, **Notificações** com **Enviar um teste** e **Modo claro**, só para este navegador ou celular. Veja [Instalar o app e ativar notificações](phone-app.md). No [Omarchy](omarchy.md), há também **Tema do Omarchy**. De meados de dezembro ao início de janeiro, **Visual de fim de ano** desativa a neve e o chapéu do robô.
- **Entrada por voz**: como sua fala vira texto e qual voz é usada em **Falar ao vivo**. Veja [Entrada por voz](voice-input.md) e [Falar ao vivo](talk-live.md).
- **Abrir o navegador da Machine ↗**: o navegador que sua Machine usa em sites como o LinkedIn.
- **Regras do Fleet**: veja [Regras de compartilhamento](sharing-rules.md).
- **Exportar**:
  - **Tudo**: tudo o que sua Machine sabe em um arquivo criptografado, para transferir ou guardar, e **Importar** para importar um arquivo. Veja [Mudar para outro computador](moving.md).
  - **Conhecimento para outra IA**: o que sua Machine aprendeu, em arquivos que qualquer IA pode ler. Veja [Conhecimento para outra IA](knowledge-export.md).

## Versão

A versão em execução na sua Machine. As atualizações são instaladas automaticamente. Quando uma versão mais recente está pronta em uma Machine hospedada, **Atualizar agora** instala a atualização imediatamente. Isso leva alguns minutos e seus dados são mantidos. **Código-fonte** abre o código da versão em execução.

No seu próprio computador, uma tarefa noturna instala cada nova versão assinada no Linux, Windows e macOS. Uma tarefa avisa se uma atualização falhar ou ficar uma semana atrasada. Veja [Use a The Machine no seu próprio computador](self-hosted-setup.md).

## Busca por significado

Em **Configurações**, **Modelo**. A busca encontra e-mails, mensagens e notas pelo assunto, não apenas pelas palavras usadas. Em uma Machine hospedada, uma IA pequena faz isso na própria Machine, sem enviar nada para outro lugar. O recurso fica ativado a partir de 8 GB de memória. Com 4 GB, você pode ativá-lo pelo botão. Ele usa cerca de meio gigabyte, então pode deixar uma Machine ocupada mais lenta. Quando está desativado, a preparação das tarefas ainda busca mensagens relacionadas pelas palavras.

No seu próprio computador, essa opção fica no bloco `embeddings` de `config.json`. Reinicie a Machine depois de mudar a configuração.

## Nesta Machine

Quando sua Machine é executada no seu próprio computador, algumas tarefas são feitas ali, em um terminal:

- O arquivo de configurações, `config.json`: todas as configurações em um só lugar. Reinicie a Machine depois de mudar uma configuração.
- `assistant connect`: adicione uma fonte, como `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off`: mensagens no Telegram. Veja [Telegram](telegram.md).
- `assistant doctor`: verifica tudo e mostra como corrigir cada problema. Enquanto o mecanismo da The Machine está em execução, também informa quanto fez, o que falhou e, se você usa OpenClaw, o que ele fez, somente em números.

## Seus endereços

Todos os seus endereços encontrados pela Machine: suas contas, aliases do Gmail ou Outlook, seu calendário e seus perfis no Slack e no Intercom. E-mails e reuniões de qualquer um deles contam como seus. **Remover** tira os que não são seus.

Um endereço compartilhado, como info@ ou um Grupo do Google, nunca conta por conta própria. Um endereço sobre o qual a Machine não tem certeza fica em **Talvez seus**. Escolha uma opção:

- **Meu: só eu respondo**: o endereço conta como seu. E-mails enviados para ele podem virar suas tarefas.
- **Da equipe: outros também respondem**: o endereço não é seu. E-mails enviados somente para ele não criam tarefas nem rascunhos para você. Ainda assim, ajudam a preencher o Graph.
- **Não é meu**: o endereço não conta como seu.

Escolha com base em quem responde ao endereço hoje. Uma caixa de entrada da equipe, como support@, pertence à equipe. Um endereço como partnerships@, ao qual só você responde, é seu. Mude a opção quando outras pessoas também começarem a responder.

**Mudar** na linha do endereço permite alterar a opção depois. Seu endereço de acesso é sempre seu.

### Domínios da sua empresa

Os domínios dos seus endereços contam como domínios da sua empresa. Você também usa outro domínio, como acme.co além de acme.com? Digite-o em **Domínios da sua empresa** e pressione **Adicionar**.

As pessoas desses domínios passam a ser colegas, nunca clientes: as conversas delas não aparecem no Graph da equipe, e nenhuma organização é criada para elas. **Remover** exclui o domínio da lista. Não é possível adicionar domínios de e-mail gratuitos, como gmail.com.

Um alias seu do Gmail também pode aparecer no campo **De** de um rascunho, se o Gmail confirmar que você pode enviar e-mails por ele. Veja [Gmail](gmail.md#what-it-can-send).
