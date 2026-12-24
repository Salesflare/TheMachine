---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 9477221e7cf2bbb4
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que está pasando a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con fases, como las oportunidades de un CRM.

Los cambios que haces aparecen al instante. Las personas nuevas, los mensajes nuevos en sus cronologías y los datos consultados aparecen en un plazo de 30 minutos.

## Volver a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página actual y, debajo, los de **En otras partes de tu Graph**.

También puedes describir en tu idioma a quién o qué buscas: *fundadores de empresas de software en Bélgica con quienes no hablo desde el verano*. Si no hay nada con ese nombre, pulsa Intro o **Filtrar personas por «…»** y tu Machine configurará los filtros por ti. Aparecen encima de la lista, como cualquier otro filtro, para que veas qué ha entendido.

Si no puede filtrar por algo o no encuentra coincidencias en tu Graph, te lo indica en una línea y aplica el resto. Una descripción nueva sustituye los filtros que tenías. En **Equipo**, y sin un modelo, el campo solo sirve para buscar.

Tu modelo recibe la frase y los valores de los filtros que tienes, como los sectores, las etiquetas y los tableros. Nunca recibe las personas, organizaciones ni proyectos de la lista.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, por ejemplo, **Hoy se han actualizado 4 personas**. Púlsala para ver quién y qué ha cambiado. Al abrir un nombre, se muestra su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y tarjeta del tablero que haya cambiado hoy. Solo cuenta los cambios que ha hecho tu Machine desde la medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros.

- Personas: cargo, qué es esa persona para ti, organización, sector, país, ciudad, cercanía, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Organizaciones: sector, especialidad, qué es para ti, tamaño, país, ciudad, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Proyectos: propietario, tablero, fase, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

**Cargo**, **Qué es para ti** y **Ciudad** admiten varias palabras separadas por comas, como *fundador, CEO*. El sector de una persona es el de su organización, al igual que su país y ciudad cuando no se conocen los propios. **En contacto desde** y **Sin contacto desde** admiten una fecha.

Los filtros que has elegido aparecen encima de la lista. Pulsa uno para cambiarlo, **×** para quitarlo o **Borrar** para eliminarlos todos. En Proyectos, la lista y el tablero comparten un solo filtro. En el móvil, los filtros se abren en una hoja.

El menú de ordenación cambia el orden de la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordenan por actividad más reciente, nombre, fase, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de la página de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo guarda, **Cancelar** o Escape descarta el cambio y **Quitar** lo deja vacío.

**Gestionar campos** (**Añadir un campo** si todavía no hay ninguno) añade o quita campos de todos los registros de ese tipo. **Nuevo campo** añade uno: de texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las etiquetas de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite establecerlo o corregirlo: el mes y el día, y el año si lo sabes (en ese caso, también se muestra su edad).

El dato que añades tú tiene prioridad sobre todas las fuentes y se conserva. **Quitar** lo elimina; no vuelve a aparecer desde un contacto ni desde una importación.

Si no hay ningún cumpleaños, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina de cumpleaños lee el mismo dato que aparece en la página. El cumpleaños es personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine intenta identificar cada una según los encabezados y su contenido. Puedes cambiar cualquier asignación. Si se puede usar tu modelo, también las revisa y explica brevemente los casos dudosos. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no pudieron leer.
2. Revisa las correcciones. **Revisar** las muestra con el valor anterior y el nuevo: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en direcciones de correo (gmial.com), sitios web convertidos a su dominio, fechas y valores en cualquier formato ("€12k" se convierte en 12000), varias etiquetas en una celda, una fase escrita de otra forma y una misma fila repetida. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila se marca como nueva, coincidente con una que ya está en tu Graph o como omitida, con el motivo. Una persona coincide por correo (o, si no tiene, por nombre y organización); una organización, por sitio web o nombre; y un proyecto, por nombre.
4. **Importar** añade los registros nuevos y completa los coincidentes. Las celdas vacías no cambian nada.

**Deshacer** justo después de importar, o **Deshacer la última importación** debajo del menú de ordenación, revierte la última importación si esos registros no han cambiado desde entonces. Si se sobrescribiría una corrección posterior, te indica el motivo en su lugar. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Contigo de su página. Eres tú, salvo que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mío, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite filtrar por quién lo ha compartido, por una organización (Personas) o por estado (Proyectos). Lo que añadas ahí es tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas. Lo que ellos comparten aparece en la tuya. Cada conversación indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros solo lo cuentan una vez. Mantén el cursor sobre la lista **via** abreviada o tócala para ver quién lo ha compartido.
