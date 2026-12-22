---
title: Escrever um novo e-mail
area: cards
summary: Clique em um endereço de e-mail para escrever pela sua própria caixa de e-mail, na mesma janela do rascunho de uma tarefa.
covers: email-composer
code: machine/app/mail.py, dashboard/todos-compose.js, dashboard/todos-kept.js, dashboard/todos-kept-box.js
order: 12
translated: 8d30ff6a85d59b87
---
## Abrir

Clique em um endereço de e-mail na página de alguém no Graph ou em um link de uma tarefa ou de um chat. A janela **Novo e-mail** abre com esse endereço, e os campos de assunto e mensagem vazios. No celular, ela ocupa a tela toda.

O campo **De** começa com a caixa de e-mail daquela pessoa: a caixa de trabalho para um contato profissional e a caixa pessoal para familiares e amigos. Clique nele para escolher outra caixa de e-mail sua ou um alias confirmado.

Em um Fleet de Trabalho, pode aparecer uma linha acima da mensagem informando que [alguém da equipe acabou de falar](team-graph.md#before-you-write-to-someone) com essa pessoa.

## Enviar

Escreva o assunto e a mensagem. Se quiser, use negrito, listas e links. Nada é enviado até você clicar em **Enviar agora**. Ou clique em **Enviar mais tarde** e escolha quando enviar. Saiba mais em [Enviar mais tarde](send-later.md).

O e-mail é enviado como qualquer rascunho que você aprovar: aparece como enviado na tarefa correspondente, na página da pessoa e na sua caixa de e-mail. Enquanto aparecer como **Aguardando envio**, [cancele o envio pela tarefa](card-chat.md). Se não for possível enviar, o e-mail fica na tarefa, pronto para ser enviado por lá.

## Se você não enviar

Feche a janela com Esc, × ou **Voltar**. O que você escreveu será salvo junto com o assunto, o campo De e os destinatários. Nada é enviado automaticamente.

- Um novo e-mail fica acima das suas tarefas como **E-mail não enviado para**, com as opções **Continuar** e **Descartar**.
- Um rascunho editado aparece como **Editado, não enviado** na tarefa, em todos os canais. Abra-o novamente para ver o texto que escreveu. Um follow-up editado em **Revisar** funciona da mesma forma.
- Depois que a página é recarregada ou se o celular fechar o app, a janela que estava aberta volta a aparecer.

**Descartar** na janela apaga o que você escreveu, e **Desfazer** recupera o texto. Uma mensagem enviada, agendada ou descartada não pode ser recuperada.

Se o rascunho tiver mudado nesse meio-tempo, você verá o novo rascunho, e **Usar** mostrará o que você escreveu. Nenhum dos dois substitui o outro até você enviar. O mesmo vale para duas abas com textos diferentes.

O que você escreveu também fica salvo em **Nova tarefa**, **Pedir mudanças**, em uma resposta para sua Machine e em uma revisão para outra pessoa. **Cancelar** apaga o texto.

O que você escreveu fica salvo apenas neste navegador, criptografado, por 30 dias. O texto é apagado quando você sai da conta ou outra pessoa entra. Ele não aparece em outros dispositivos. Sem https, fica salvo apenas enquanto a página estiver aberta.

## Seu próprio app de e-mail

**Abrir no seu e-mail** abre seu próprio app de e-mail, com o que você já escreveu. Também é possível clicar no endereço mantendo Ctrl ou Cmd pressionado.

Só é possível enviar por caixas de e-mail com a opção **Enviar e-mails que você aprovar** ativada. Se você não tiver nenhuma, clicar em um endereço abre seu app de e-mail, como antes.
