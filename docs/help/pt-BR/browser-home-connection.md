---
title: Conexão do navegador da sua Machine pela internet de casa
area: troubleshooting
summary: Faça o navegador da sua Machine hospedada acessar a internet pela sua conexão de casa com Tailscale, para que os sites aceitem seus logins.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
Alguns sites, como LinkedIn, X e sites protegidos por uma verificação do Cloudflare, recusam logins feitos por um navegador na nuvem. Na página de configuração, você pode fazer o navegador da sua Machine hospedada acessar a internet pela sua conexão de casa com Tailscale. É grátis, leva cerca de 10 minutos e quase tudo acontece automaticamente.

## Configurar

1. Na página de configuração, abaixo do navegador da sua Machine, selecione **Tailscale** e toque em **Entrar no Tailscale**. Entre na sua conta ou crie uma conta grátis.
2. Instale o Tailscale em um computador de casa que fique ligado e entre nele com a mesma conta. Não use um celular: ele entra em suspensão.
3. Configure esse computador como nó de saída. A página de configuração mostra o menu do sistema dele. No Linux, execute `sudo tailscale set --advertise-exit-node`.
4. Toque em **Abrir no Tailscale** e permita o acesso: **Configurações da Machine**, **Editar configurações de rota**, **Usar como nó de saída**, **Salvar**. No mesmo menu, selecione **Desativar expiração da chave**.

A página de configuração marca cada etapa automaticamente. Se houver apenas um nó de saída, seu navegador começa a usá-lo na hora. Se houver mais de um, escolha um e toque em **Usar este nó de saída**.

## Testar

Toque em **Testar**. A página mostra como seu navegador aparece na internet: sua cidade e seu provedor de internet.

## Quando o computador de casa estiver desligado

Seu navegador acessa a internet diretamente pela sua Machine e volta a usar sua conexão de casa assim que o computador ligar novamente. Saiu do Tailscale? Toque em **Entrar de novo**. O Tailscale desconecta os dispositivos após 6 meses, a menos que a expiração da chave esteja desativada. A página de configuração mostra a data.

## Parar de usar

Toque em **Parar de usar** para voltar a acessar a internet diretamente. **Desconectar do Tailscale também** desconecta o navegador da sua Machine do Tailscale. O console de administração do Tailscale passa a mostrar o dispositivo como expirado, e você pode removê-lo por lá.
