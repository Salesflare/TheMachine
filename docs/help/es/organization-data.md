---
title: Datos de la organización
area: graph
summary: Sector, tamaño, ubicación y logotipo de cada organización, consultados a partir de su dirección web.
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## De dónde salen

- En una Machine alojada, los datos de la organización se consultan por ti, sin coste.
- En tu ordenador, esta función está desactivada hasta que añadas una clave de un servicio de consulta, como Apollo, People Data Labs o Hunter. Consulta la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Solo se envía la dirección web de la organización, nunca tus mensajes ni las personas que conoces allí. Una Machine alojada, o una que esté en The Machine Network, consulta hasta 1.000 organizaciones al día. En los demás casos, consulta hasta 50. Los datos se actualizan cada 90 días. Nunca se consultan sitios compartidos ni proveedores de correo, como gmail.com. Las personas tienen su propia consulta: consulta [Cargo y foto](people.md#job-title-and-photo).

Si la consulta no encuentra un logotipo, The Machine usa el icono que indica el sitio web de la organización y lo guarda en tu Machine. Ningún servicio de logotipos sabe con quién tratas. Si hay un logotipo y un icono, en espacios pequeños, como la línea de una tarea, se muestra el icono cuadrado.

Si la consulta encuentra especialidades de la organización, se muestran hasta 5 debajo de su descripción. También puedes filtrar la lista de organizaciones por especialidad: **Filtrar** y luego **Especialidad**. Si al consultar los datos de una persona también se obtienen los de su empresa, esos datos se añaden a la organización, sin necesidad de consultarla por separado. Los datos consultados en los últimos 90 días no cambian.

## Corregir una organización incorrecta

En la página de la organización:

- Pulsa **Editar** para cambiar el nombre, el sector, el tamaño, la ubicación, el año de fundación, la descripción, el sitio web, LinkedIn, las notas y tu relación con la organización. Los cambios se guardan. Si dejas un campo vacío, se volverá a usar el valor consultado.
- Pulsa **Empresa equivocada, borrar datos**, dentro de **Editar**, si se ha seleccionado la empresa equivocada.
- Pulsa **Volver a buscar**, que aparece cuando se han borrado los datos, para consultar datos nuevos.
