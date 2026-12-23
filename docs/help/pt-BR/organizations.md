---
title: Organizações
area: graph
summary: As empresas nas suas mensagens: páginas, pessoas e projetos, além de como adicionar, editar ou combinar organizações.
code: machine/graph/core.py, machine/people/crm.py, enrichment.py, dashboard.html
order: 3
translated: b23c57b79ec5ff76
---
Empresas identificadas pelos endereços e nomes nas suas mensagens. O setor, o porte, a localização e o logotipo são pesquisados: veja [Detalhes da organização](organization-data.md).

## Página de uma organização

A página segue o mesmo formato da página de uma pessoa: logotipo, nome e o que ela faz, uma linha sobre seu contato com ela, depois **Contato** (site e LinkedIn), **Com você** (o que ela representa para você), as pessoas que trabalham nela e a **Linha do tempo**.

A lista de **Projetos** mostra primeiro os que estão abertos, cada um com sua etapa. **Documentos** lista os documentos de propriedade das pessoas da organização ou editados por elas mais recentemente ([Documentos](docs.md#on-people-and-projects)). A linha do tempo reúne as mensagens das pessoas da organização, as conversas do Intercom originadas no domínio dela e as movimentações dos projetos. Veja [Linha do tempo](people.md#timeline).

**Perguntar ao Fleet quem conhece** ajuda você a encontrar um caminho até ela pela sua Fleet.

## Adicionar uma organização

Use **Nova organização** no topo da página Organizações ou **+** na barra superior do celular. Informe um nome e o site da organização. Se houver uma organização parecida no seu Graph, ela aparecerá primeiro no formulário para você abrir a página existente. **Adicionar** abre a página da nova organização.

Você pode excluir uma organização que adicionou pelo menu **⋯** dela, desde que ninguém faça parte dela.

## Editar uma organização

Use **Editar** no topo para mudar os detalhes e o que a organização representa para você. Para trocar o logotipo, clique nele: escolha **Enviar uma imagem**, selecione uma das imagens encontradas para a organização ou use **Remover foto**. Um novo logotipo aparece inteiro no círculo de recorte, sobre um fundo branco, para que uma imagem horizontal caiba. Arraste e amplie ou reduza a imagem para ajustá-la e depois use **Salvar**.

## Combinar duas organizações

Organizações que parecem duplicadas aparecem na parte superior da página Organizações. **Revisar** mostra essas organizações em **Mesma organização?**. Escolha **Mesclar** ou **Não é a mesma**.

Para fazer isso por conta própria, use **⋯** e depois **Mesma organização que…** na página de uma organização para incorporá-la a outra, junto com as pessoas, os projetos e as notas dela.

Use **Adicionar um site…** para incluir outro site da organização, como o .io além do .com. As pessoas com um endereço nesse domínio passam a fazer parte dela, e os detalhes são pesquisados para cada site.

Os sites aparecem em **Sites**, cada um com a opção **Separar** para desfazer a combinação. As alterações feitas depois na organização combinada são mantidas.

## E-mails de aquecimento

E-mails de ferramentas de aquecimento ficam separados, em "Ocultos como aquecimento", com a opção **Desfazer** para cada domínio.
