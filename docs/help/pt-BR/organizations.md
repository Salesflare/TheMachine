---
title: Organizações
area: graph
summary: As empresas nas suas mensagens: páginas, pessoas e projetos, e como adicionar, editar ou combinar organizações.
code: machine/graph/core.py, crm.py, enrichment.py, dashboard.html
order: 3
translated: d6dcb422a36d56b1
---
As empresas são identificadas pelos endereços e nomes nas suas mensagens. O setor, o porte, a localização e o logotipo são pesquisados: veja [Detalhes da organização](organization-data.md).

## Página de uma organização

A página segue o mesmo formato da de uma pessoa: logotipo, nome e o que ela faz, uma linha sobre seu contato com ela, depois **Contato** (site e LinkedIn), **Com você** (o que ela representa para você), as pessoas que trabalham nela e a **Linha do tempo**.

A lista de **Projetos** mostra primeiro os que estão abertos, cada um com sua etapa. **Documentos** lista os arquivos pertencentes às pessoas da organização ou editados por elas mais recentemente ([Documentos](docs.md#on-people-and-projects)). A linha do tempo reúne as mensagens das pessoas, as conversas do Intercom do domínio da organização e as movimentações dos projetos. Veja [Linha do tempo](people.md#timeline).

**Pergunte ao Fleet quem conhece** encontra um caminho até ela pela sua Fleet.

## Adicionar uma organização

Clique em **Nova organização** no topo da página Organizações ou em **+** na barra superior do celular. Informe o nome e o site. Se já houver uma organização parecida no seu Graph, o formulário a mostra primeiro para você poder abrir essa organização. **Adicionar** abre a nova página.

Você pode excluir uma organização que adicionou pelo menu **⋯**, desde que ninguém esteja associado a ela.

## Editar uma organização

Clique em **Editar** no topo para alterar os detalhes e o que ela representa para você. Para mudar o logotipo, clique nele e escolha **Enviar uma imagem**, selecione uma das imagens encontradas ou clique em **Remover foto**. Um novo logotipo aparece inteiro dentro do círculo de corte, sobre um fundo branco, para que uma imagem larga caiba. Arraste e amplie ou reduza para ajustar e clique em **Salvar**.

## Combinar duas organizações

Possíveis duplicatas aparecem no topo da página Organizações. Clique em **Revisar** para analisá-las em **Mesma organização?** e escolher **Mesclar** ou **Não é a mesma**.

Para fazer isso por conta própria, no menu **⋯** da página de uma organização, clique em **Mesma organização que…** para incorporá-la a outra, junto com as pessoas, os projetos e as notas.

**Adicionar um site…** inclui outro site da organização, como o domínio .io além do .com. Pessoas com um endereço nesse domínio são associadas a ela, e os detalhes são pesquisados para cada site.

Os sites aparecem em **Sites**, cada um com a opção **Separar** para desfazer a associação. As edições feitas depois na organização combinada são mantidas.

## E-mails de warm-up

As mensagens de ferramentas de warm-up de e-mail ficam separadas, em “Ocultas como warm-up”. Clique em **Desfazer** para cada domínio.
