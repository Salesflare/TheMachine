---
title: Configurações
area: settings
summary: Onde encontrar cada configuração, do modo claro à segurança e à sua conta.
covers: settings:general
code: dashboard.html
order: 1
translated: 62218b60d81798f7
---
Abra **Configurações** pela engrenagem na parte de cima. As abas:

- **Conta**: **Seus endereços** (os que contam como seus) e **Sair**, na parte de cima. Em uma Machine hospedada, também ficam aqui seu plano, faturas, Fleet, amigos, acesso e dados, com **Cancelar plano** e **Excluir conta** na parte de baixo. Em uma Machine no seu próprio computador, conectada à Network: seu Fleet, nome de usuário, amigos e acesso, cada um com um link que abre essa parte da sua conta (acesse por lá), e **Excluir conta** na parte de baixo. Se ainda não estiver conectada: **Entrar na Network**, na parte de cima. Veja [Planos e cobrança](plans-and-billing.md).
- **Geral**: idioma e região, este dispositivo, entrada por voz, navegador da sua Machine, Fleet, exportação e importação, e a versão em execução. Se não houver uma aba Conta, **Entrar na Network** aparece no final.
- **Segurança**: Padrão ou Cuidadoso. Veja [Níveis de segurança](security-levels.md). Também aparece **Acesso de suporte** enquanto estiver ativado: veja [Fale com o suporte](get-support.md#support-access).
- **Atividade**: tudo o que a The Machine fez por você, começando pelo mais recente. Veja [Atividade](activity.md).
- **Notificações**: o que chega até você e onde, além do seu horário de trabalho. Veja [Notificações](notifications.md) e [Horário de trabalho](work-hours.md).
- **Escrita**: assinaturas e seu jeito de escrever. Veja [Escrita](writing.md).
- **Habilidades**: instruções que sua Machine segue. Veja [Habilidades](skills.md).
- **Apps**: os apps da The Machine para seu celular e computador, seguidos pelo Claude, ChatGPT e outras IAs conectadas, e o que cada uma pode fazer. No computador, a lista inclui o app para Windows, Mac e Linux, com **Baixar** para Windows e Linux e a **Mac App Store** para Mac, além de indicar qual está instalado **Este computador**. Veja [O app para celular](mobile-app.md), [O app para computador](desktop-app.md) e [Conectar outras IAs](ai-connections.md).
- **Modelo**: a IA que lê e escreve rascunhos para você, e os limites dela. Veja [Modelo](model.md). Também há **Codex e Claude Code**: veja [Passar para Claude Code ou Codex](hand-to-agent.md). E **Busca por significado**, abaixo.

Uma aba sem nada para mostrar fica oculta.

## Geral

- **Idioma e região**: sua **Região** define como datas, horários e números são exibidos (24 de out. ou 24 out.). **Formato de hora** define o formato de 12 horas (2:05 PM) ou 24 horas (14:05). As tarefas, o Telegram, o resumo e as mensagens do Fleet seguem essas duas configurações. Uma Machine hospedada começa com o fuso horário escolhido no cadastro.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. Por padrão, é usado o idioma do navegador. O painel, a Ajuda, as notificações, o Telegram, o resumo semanal e as tarefas escritas pela sua Machine mudam assim que você escolhe um idioma. O texto antigo permanece como estava. As pessoas da equipe recebem perguntas do Fleet e da Família no próprio idioma, e os rascunhos para outras pessoas permanecem no idioma da conversa.
- **Este dispositivo**: **Instalar app**, **Notificações** com **Enviar um teste** e **Modo claro**, apenas neste navegador ou celular. Veja [Instalar o app e ativar notificações](phone-app.md). No [Omarchy](omarchy.md), também há **Tema do Omarchy**.
- **Entrada por voz**: como o que você fala vira texto e qual voz é usada no Talk live. Veja [Entrada por voz](voice-input.md) e [Converse ao vivo](talk-live.md).
- **Abrir o navegador da Machine ↗**: o navegador que sua Machine usa para sites como o LinkedIn.
- **Regras do Fleet**: veja [Regras de compartilhamento](sharing-rules.md).
- **Exportar**:
  - **Tudo**: tudo o que sua Machine sabe em um único arquivo criptografado, para transferir ou guardar, e **Importar** para importar um arquivo. Veja [Transferir para outro computador](moving.md).
  - **Conhecimento para outra IA**: o que sua Machine aprendeu, em arquivos que qualquer IA pode ler. Veja [Conhecimento para outra IA](knowledge-export.md).

## Versão

A versão que sua Machine está usando. As atualizações são instaladas automaticamente. Quando uma versão mais recente fica disponível em uma Machine hospedada, **Atualizar agora** instala a atualização na hora. Isso leva alguns minutos, e seus dados são mantidos.

No seu próprio computador, um temporizador diário instala cada nova versão assinada no Linux. Veja [Rode no seu próprio computador](self-hosted-setup.md).

## Busca por significado

Em **Configurações**, **Modelo**. A busca encontra e-mails, mensagens e notas pelo assunto, não apenas pelas palavras usadas. Em uma Machine hospedada, uma pequena IA na própria Machine faz a busca, sem enviar nada para outro lugar. Ela fica ativada a partir de 8 GB de memória. Com 4 GB, ative-a pelo botão. Ela usa cerca de meio gigabyte, então uma Machine ocupada pode ficar mais lenta. Quando está desativada, a preparação de uma tarefa ainda procura mensagens relacionadas pelas palavras.

No seu próprio computador, ela fica no bloco `embeddings` em `config.json`. Reinicie a Machine depois de fazer uma alteração.

## Nesta Machine

Quando sua Machine está no seu próprio computador, algumas tarefas são feitas lá, em um terminal:

- O arquivo de configurações, `config.json`: todas as configurações em um só lugar. Reinicie a Machine depois de fazer uma alteração.
- `assistant connect`: adicione uma fonte, como `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off`: mensagens no Telegram. Veja [Telegram](telegram.md).
- `assistant doctor`: verifica tudo e mostra uma solução para cada problema.

## Seus endereços

Todos os seus endereços encontrados pela Machine: suas contas, aliases do Gmail ou Outlook, seu calendário e seus perfis do Slack e Intercom. E-mails e reuniões de qualquer um deles contam como seus. **Remover** os que não forem seus.

Um endereço compartilhado, como info@ ou um Grupo do Google, nunca conta por si só. Os endereços sobre os quais a Machine não tem certeza ficam em **Talvez seus**. Escolha uma opção:

- **Meu: só eu respondo**: conta como seu. E-mails enviados para esse endereço podem virar tarefas suas.
- **Da equipe: outros também respondem**: não é seu. E-mails enviados apenas para esse endereço não geram tarefas nem rascunhos para você. Mesmo assim, eles preenchem o Graph da equipe.
- **Não é meu**: não vai contar como seu.

Escolha de acordo com quem responde hoje. Uma caixa de entrada da equipe, como support@, pertence à equipe. Um endereço como partnerships@, que só você responde, é seu. Mude a opção quando outras pessoas também começarem a responder.

**Mudar** na linha do endereço permite alterar a opção depois. Seu próprio endereço de acesso é sempre seu.

### Domínios da sua empresa

Os domínios dos seus próprios endereços contam como domínios da sua empresa. Usa também outro domínio, como acme.co além de acme.com? Digite-o em **Domínios da sua empresa** e pressione **Adicionar**.

As pessoas desses domínios passam a ser colegas, nunca clientes: as conversas delas ficam fora do Graph da equipe, e nenhuma organização é criada para elas. **Remover** exclui o domínio. Não é possível adicionar domínios de e-mail gratuitos, como gmail.com.

Um alias seu do Gmail também pode aparecer no campo **From** de um rascunho, quando o Gmail confirmar que você pode enviar e-mails usando esse endereço. Veja [Gmail](gmail.md#what-it-can-send).
