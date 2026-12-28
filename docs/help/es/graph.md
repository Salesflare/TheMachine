---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día por sí solos.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 20f15968a3d7574b
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que ocurre, a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con etapas, como las oportunidades de un CRM.

Los cambios que haces se muestran al momento. Las personas nuevas, los mensajes nuevos en sus cronologías y los detalles consultados aparecen en menos de 30 minutos.

## Volver a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la misma conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y, debajo, el resto en **En otras partes de tu Graph**.

También puedes describir en tu idioma a quién o qué buscas: *fundadores de software en Bélgica con quienes no hablo desde el verano*. Si no hay nada con ese nombre, pulsa Intro o **Filtrar personas por «…»**, y tu Machine configurará los filtros por ti. Aparecen encima de la lista, como cualquier filtro, para que veas qué ha entendido.

Si no puede filtrar por algo, o no encuentra nada que coincida en tu Graph, te lo indica en una línea y aplica el resto. Una descripción nueva sustituye los filtros que tenías. En **Equipo**, y sin un modelo, el campo solo sirve para buscar.

Tu modelo recibe tu frase y los valores de los filtros que tienes, como sectores, etiquetas y tableros. Nunca recibe las personas, organizaciones o proyectos de la lista.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, por ejemplo, **4 personas actualizadas hoy**. Tócala para ver quién y qué ha cambiado; al abrir un nombre, se muestra su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y mosaico del tablero que haya cambiado hoy. Solo cuenta los cambios hechos por tu Machine desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros.

- Personas: cargo, qué es para ti, organización, sector, país, ciudad, cercanía, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Organizaciones: sector, especialidad, qué es para ti, tamaño, país, ciudad, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Proyectos: propietario, tablero, etapa, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

**Cargo**, **Qué es para ti** y **Ciudad** admiten varias palabras separadas por comas, como *fundador, CEO*. El sector de una persona es el de su organización, igual que su país y ciudad si no se conocen los datos propios. **En contacto desde** y **Sin contacto desde** admiten una fecha.

Los filtros que has elegido aparecen encima de la lista. Toca uno para cambiarlo, **×** para quitarlo o **Borrar** para eliminarlos todos. En Proyectos, la lista y el tablero comparten un único filtro. En el móvil, se abren en una hoja.

El menú de ordenación permite ordenar la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordenan por última actividad, nombre, etapa, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de la página de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo conserva, **Cancelar** o Escape descarta los cambios y **Quitar** lo borra.

**Gestionar campos** (**Añadir un campo** si todavía no hay ninguno) añade o quita campos de todos los registros de ese tipo. **Nuevo campo** añade uno: de texto, número, fecha o con opciones de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite establecerlo o corregirlo: el mes y el día, y el año si lo sabes (en ese caso, también aparece su edad).

El dato que añadas tú tiene prioridad sobre todas las fuentes y se conserva. **Quitar** lo elimina; ni un contacto ni una importación lo vuelven a añadir.

Si dos fuentes indican días distintos, pueden aparecer ambos con su origen: pulsa el correcto. Si no aparece ninguno, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina de cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, tampoco en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, permite añadir una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine intenta identificarlas por los encabezados y su contenido; puedes cambiar cualquiera. Si tu modelo está disponible, también las revisa e indica brevemente los casos que no tiene claros. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no han podido leer.
2. Revisa las correcciones. **Revisar** las muestra antes y después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en correos (gmial.com), sitios web convertidos a su dominio, fechas y valores en cualquier formato («€12k» equivale a 12000), varias etiquetas en una celda, una etapa escrita de otra forma y filas duplicadas. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila se marca como nueva, coincide con una que ya está en tu Graph o se omite, con una explicación. Las personas coinciden por correo (si no, por nombre y organización); las organizaciones, por sitio web o nombre; los proyectos, por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer** justo después, o **Deshacer la última importación** debajo del menú de ordenación, revierte la última importación si esos registros no han cambiado desde entonces. Si eso sobrescribiría una corrección posterior, te explica el motivo. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Contigo de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mía, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite reducir la lista por quién lo ha compartido, una organización (Personas) o el estado (Proyectos). Lo que añadas ahí es tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas, y lo que compartan ellos aparece en la tuya. Cada conversación indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros lo cuentan una sola vez. Pasa el cursor o toca una lista abreviada de **vía** para ver quién lo ha compartido.
