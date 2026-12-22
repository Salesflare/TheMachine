---
title: Sessão encerrada em um site
area: troubleshooting
summary: LinkedIn ou X encerrou a sessão da sua Machine. Faça login novamente, só desta vez ou de forma permanente.
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
Sites como LinkedIn e X são acessados no navegador da sua Machine. Às vezes, um site encerra a sessão.

## Faça login novamente

**Conexões** e o topo da lista de tarefas avisam quando a sessão foi encerrada. Clique em **Entre aqui** e faça login na pequena janela que aparece no painel.

Marque **Salvar para a próxima vez** para fazer login com um toque se isso acontecer de novo. A senha fica criptografada na sua Machine, e a IA nunca a vê. Se você tiver várias contas no mesmo site, **Salvar como** permite dar um nome a esta conta (Trabalho, Pessoal), e a janela pergunta qual usar quando a tarefa não especificar.

## Senhas e códigos

Digite as senhas manualmente. Você também precisa inserir os códigos da verificação em duas etapas.

Os logins salvos ficam em **Conexões**, **Logins**. **Esquecer** remove um login. **Importar** traz logins de um gerenciador de senhas, pela página de exportação dele no navegador da sua Machine ou por um arquivo exportado.

## Se o site recusar o login ou pedir uma verificação de robô

O LinkedIn, o X e sites protegidos por uma verificação da Cloudflare costumam recusar logins feitos por um navegador na nuvem. Em uma Machine hospedada, aparece a opção **Entrar pela sua conexão de casa**. Ela abre sua página de configuração, onde o navegador da sua Machine pode acessar a internet pela sua conexão de casa usando Tailscale ou pelo seu próprio proxy. Depois, faça login novamente.

No seu próprio computador, você não precisa fazer isso: o navegador já está na sua rede de casa.
