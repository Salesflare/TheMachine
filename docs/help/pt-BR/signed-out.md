---
title: Saiu da conta de um site
area: troubleshooting
summary: O LinkedIn ou o X desconectou sua Machine. Faça login de novo, só desta vez ou para não precisar repetir.
covers:
code: machine/setup/browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 2ba766b04ed62988
---
Sites como LinkedIn e X são acessados pelo navegador próprio da sua Machine. Às vezes, um site encerra a sessão dela.

## Entre de novo

**Conexões** e o topo das suas tarefas indicam quando a sessão foi encerrada. Clique em **Entre aqui** e faça login em uma pequena janela no painel.

Marque **Salvar para a próxima vez** para entrar de novo com um toque se isso acontecer outra vez. A senha fica criptografada na sua Machine, e a IA nunca tem acesso a ela. Se você tiver várias contas no mesmo site, **Salvar como** dá um nome a esta conta (Trabalho, Pessoal), e a janela pergunta qual usar quando a tarefa não especificar.

## Senhas e códigos

Digite as senhas você mesmo. Os códigos de verificação em duas etapas também precisam ser digitados por você.

Os logins salvos ficam em **Conexões**, **Logins**. **Esquecer** remove um login. **Importar** importa logins de um gerenciador de senhas, pela página de exportação dele no navegador da sua Machine ou por um arquivo de exportação.

## Se o site recusar o acesso ou pedir uma verificação de robô

O LinkedIn, o X e sites com uma verificação da Cloudflare muitas vezes recusam logins feitos em um navegador na nuvem. Em uma Machine hospedada, a tela de login mostra **Entrar pela sua conexão de casa**. Essa opção abre sua página de configuração, onde o navegador da sua Machine pode acessar a internet pela sua conexão de casa com o Tailscale ou por um proxy seu. Depois, faça login de novo.

No seu próprio computador, você não precisa fazer isso: o navegador já está conectado pela sua rede doméstica.
