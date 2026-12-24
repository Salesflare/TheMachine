---
title: Organizações
area: graph
summary: As empresas nas suas mensagens: páginas, pessoas e projetos, e como adicionar, editar ou combinar organizações.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: 7ee170ec5f4e1e4e
---
Empresas identificadas pelos endereços e nomes nas suas mensagens. O setor, o tamanho, a localização e o logotipo são pesquisados. Veja [Dados da organização](organization-data.md).

## Página de uma organização

Ela segue o mesmo formato da página de uma pessoa: logotipo, nome e o que faz, uma linha sobre como você se relaciona com ela, depois **Contato** (site e LinkedIn), **Com você** (o que ela representa para você), as pessoas que trabalham lá e a **Linha do tempo**.

Em **Projetos**, os projetos em andamento aparecem primeiro, cada um com sua etapa. **Documentos** mostra os arquivos e links que você trocou com as pessoas da organização, além de documentos e notas sobre ela ou essas pessoas ([Documentos](docs.md#on-people-and-projects)). A linha do tempo reúne as mensagens dessas pessoas, as conversas no Intercom que usam o domínio da organização e as atualizações dos projetos. Veja [Linha do tempo](people.md#timeline).

**Pergunte ao Fleet quem conhece** encontra uma conexão com a organização na sua Fleet.

## Adicionar uma organização

Clique em **Nova organização** no topo de Organizações ou em **+** na barra superior do celular. Informe o nome e o site. Se já houver uma organização parecida no seu Graph, ela aparece primeiro no formulário, para você abrir a página existente. **Adicionar** abre a página da nova organização.

Você pode excluir uma organização que adicionou pelo menu **⋯**, desde que ninguém esteja nela.

## Editar uma organização

Clique em **Editar** no topo para alterar os detalhes e o que a organização representa para você. Para mudar o logotipo, clique nele: escolha **Enviar uma imagem**, selecione uma das imagens encontradas ou clique em **Remover foto**. Um novo logotipo aparece inteiro no círculo de corte, sobre um fundo branco, para que uma imagem larga caiba. Arraste e ajuste o zoom para mudar o enquadramento e clique em **Salvar**.

## Combinar duas organizações

As organizações que parecem duplicadas aparecem no topo de Organizações. Clique em **Revisar** para ver cada uma em **Mesma organização?** e escolher **Mesclar** ou **Não é a mesma**.

Para fazer isso por conta própria, abra a página de uma organização e, no menu **⋯**, clique em **Mesma organização que…** para incorporá-la a outra, junto com as pessoas, os projetos e as notas dela.

Clique em **Adicionar um site…** para incluir outro site da organização, como o .io além do .com. As pessoas com endereços nesse domínio passam a fazer parte dela, e os detalhes são pesquisados para cada site.

Os sites aparecem em **Sites**, cada um com a opção **Separar** para desfazer a combinação. As alterações feitas depois na organização combinada são mantidas.

## E-mails de aquecimento

Os e-mails de ferramentas de aquecimento ficam separados, em “Ocultos como aquecimento”, com a opção **Desfazer** para cada domínio.
