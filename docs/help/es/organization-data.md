---
title: Detalles de organizaciones
area: graph
summary: Sector, tamaño, ubicación y un logotipo junto a cada organización, consultados a partir de su dirección web.
covers: enrichment
code: enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 5d8d83739f6bbe60
---
## De dónde salen

- En una Machine alojada, los datos de las organizaciones se consultan por ti y gratis.
- En tu propio ordenador, esta función está desactivada hasta que añadas una clave de un servicio de consulta, como Apollo, People Data Labs o Hunter. Consulta la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Solo se envía la dirección web de una organización, nunca tus mensajes ni a quién conoces allí. Una Machine alojada, o una conectada a The Machine Network, consulta hasta 1,000 organizaciones al día; en los demás casos, hasta 50. Los datos se actualizan cada 90 días. Nunca se consultan sitios compartidos ni proveedores de correo, como gmail.com. Las personas tienen su propia consulta: consulta [Cargo y foto](people.md#job-title-and-photo).

Si la consulta no encuentra un logotipo, The Machine usa el icono que indica el sitio web de la organización y lo guarda en tu Machine. Ningún servicio de logotipos averigua con quién tratas. Si hay un icono y un logotipo, en espacios pequeños, como la línea de una tarea, se muestra el icono cuadrado.

Si la consulta encuentra especialidades de la organización, se muestran hasta 5 debajo de su descripción. También puedes filtrar la lista de organizaciones por especialidad: **Filtrar** y, después, **Especialidad**. Si la consulta de una persona también devuelve los datos de su empresa, estos se añaden a la organización, así que no hace falta consultarla por separado. Los datos consultados en los últimos 90 días no cambian.

## Corregir una organización

En la página de la organización:

- Pulsa **Editar** para cambiar el nombre, el sector, el tamaño, la ubicación, el año de fundación, la descripción, el sitio web, LinkedIn, las notas y lo que representa para ti. Los cambios se conservan. Deja un campo vacío para volver a usar el valor consultado.
- Pulsa **Empresa equivocada, borrar datos**, dentro de **Editar**, si se ha seleccionado la empresa equivocada.
- **Volver a buscar**, que aparece una vez borrados los datos, obtiene información actualizada.
