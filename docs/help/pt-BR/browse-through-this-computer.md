---
title: Navegue pela internet usando o app para computador
area: troubleshooting
summary: Deixe o navegador da sua Machine hospedada acessar a internet pelo computador em que o app para computador está instalado, para que os sites vejam a sua própria conexão.
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
Alguns sites, como o LinkedIn, não permitem fazer login por um navegador na nuvem. Com o [app para computador](desktop-app.md) conectado, o navegador da sua Machine hospedada poderá acessar a internet por esse computador. Assim, os sites veem a conexão da sua casa ou do seu escritório, não a de um data center.

## Ative

Esse recurso ainda não está disponível para Machines hospedadas. Quando sua Machine tiver esse recurso, ele já estará ativado por padrão. Nas Configurações do app para computador, a opção é **Deixar minha Machine navegar por este computador**. Desative-a e o navegador da sua Machine voltará a acessar a internet diretamente, na mesma hora.

Enquanto o navegador da sua Machine estiver usando essa conexão, a caixa do robô e o ícone do app na barra de menus ou na barra de tarefas mostrarão **Sua Machine está navegando por este computador**.

## O que passa por essa conexão

Só o navegador da sua Machine, ao acessar sites: portas 80 e 443 em endereços públicos da internet. O app nunca se conecta a este computador, à sua rede doméstica ou do escritório nem a outros endereços privados, e não abre nenhuma porta no computador. Os limites são 4 MB/s de download, 1 MB/s de upload e 2 GB por dia.

## Quando o computador está desligado

O navegador da sua Machine acessa a internet diretamente pela própria Machine e volta a passar pelo computador assim que o app estiver em execução novamente.
