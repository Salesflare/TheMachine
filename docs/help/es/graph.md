---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día por sí solos.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: bb3d6a1e45eff3a8
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que ocurre, a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que ocurre, en tableros con etapas, como las operaciones de un CRM.

Tus propios cambios aparecen al momento. Las personas nuevas, los mensajes nuevos en sus cronologías y los detalles que se buscan aparecen en un plazo de 30 minutos.

## Vuelve a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y, debajo, el resto en **En otras partes de tu Graph**.

También puedes describir en tu idioma a quién o qué buscas: *fundadores de empresas de software en Bélgica con quienes no hablo desde el verano*. Si no hay nada con ese nombre, pulsa Intro o **Filtrar personas por «…»** y tu Machine aplicará los filtros por ti. Aparecen sobre la lista, como cualquier otro filtro, para que veas qué ha entendido.

Si no puede filtrar por algo o no hay nada en tu Graph que coincida, lo indica en una línea y aplica el resto. Una nueva descripción sustituye los filtros que tenías. En **Equipo**, y cuando no hay ningún modelo disponible, el campo solo sirve para buscar.

Tu modelo recibe tu frase y los valores de los filtros que tienes, como los sectores, las etiquetas y los tableros. Nunca recibe las personas, organizaciones ni proyectos de la lista.

## Actualizado hoy

Una línea discreta encima de cada lista indica qué ha actualizado hoy tu Machine, como **4 personas actualizadas hoy**. Tócala para ver quién y qué ha cambiado. Al abrir un nombre, se muestra su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y mosaico del tablero que ha cambiado hoy. Solo cuenta los cambios de tu Machine, desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros.

- Personas: cargo, qué es para ti, organización, sector, país, ciudad, cercanía, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Organizaciones: sector, especialidad, qué es para ti, tamaño, país, ciudad, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Proyectos: propietario, tablero, etapa, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

**Cargo**, **Qué es para ti** y **Ciudad** admiten varias palabras separadas por comas, como *fundador, CEO*. El sector de una persona es el de su organización. Lo mismo ocurre con el país y la ciudad si no conocemos los suyos. **En contacto desde** y **Sin contacto desde** admiten una fecha.

Los filtros que has elegido aparecen encima de la lista. Toca uno para cambiarlo, **×** para quitarlo o **Borrar** para eliminarlos todos. En Proyectos, la lista y el tablero comparten un único filtro. En el móvil, los filtros se abren en una hoja.

El menú de ordenación ordena la lista. Personas y Organizaciones se pueden ordenar por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se pueden ordenar por última actividad, nombre, etapa, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo guarda, **Cancelar** o Esc lo descarta y **Quitar** lo elimina.

**Gestionar campos** (**Añadir un campo** si no hay ninguno) añade o quita campos en todos los registros de ese tipo. **Campo nuevo** añade uno: de texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio. **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las etiquetas de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y el año si lo sabes (en ese caso, también aparece su edad).

El dato que añadas tú tiene prioridad sobre cualquier otro y no se borra. **Quitar** lo elimina. Ni un contacto ni una importación volverán a añadirlo.

Si no hay ninguno, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina de cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine intenta identificar cada una a partir de los encabezados y su contenido. Puedes cambiar cualquiera. Cuando se puede ejecutar tu modelo, también las revisa y explica brevemente en qué casos no está seguro. Solo ve los encabezados, algunos valores de cada columna y las celdas que no ha podido leer según las reglas.
2. Revisa las correcciones. **Revisar** las muestra con el antes y el después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores tipográficos en correos (gmial.com), sitios web como dominio, fechas y valores en cualquier formato ("€12k" equivale a 12000), varias etiquetas en una celda, una etapa escrita de otra forma y una misma fila repetida. Desmarca un tipo de corrección o una fila para dejarla tal como está.
3. Revisa la vista previa. Cada fila se identifica como nueva, coincidente con otra de tu Graph o se omite, con el motivo correspondiente. Una persona coincide por correo (o por nombre y organización si no hay correo), una organización por sitio web o nombre y un proyecto por nombre.
4. **Importar** añade los nuevos registros y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer**, justo después de importar, o **Deshacer la última importación**, debajo del menú de ordenación, revierte la última importación si esos registros no han cambiado desde entonces. Si se sobrescribiría una corrección posterior, explica el motivo en su lugar. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Contigo de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a **Mío**, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite limitar la lista por quién lo ha compartido, por organización (Personas) o por estado (Proyectos). Lo que añadas allí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas. Lo que ellos comparten aparece en la tuya. Cada hilo indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros solo lo cuentan una vez. Pasa el cursor por encima de la lista abreviada de **vía** o tócala para ver quién lo ha compartido.
