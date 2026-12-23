---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre actualizados automáticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 7ff4a3b1ce8b34b2
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que ocurre a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está ocurriendo, en tableros con fases, como las oportunidades de un CRM.

Tus cambios aparecen al instante. Las personas nuevas, los mensajes nuevos en sus cronologías y los datos consultados aparecen en un máximo de 30 minutos.

## Volver a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la misma conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y, debajo, los de **En otras partes de tu Graph**.

También puedes describir con tus propias palabras a quién o qué buscas: *fundadores de empresas de software en Bélgica con quienes no hablo desde el verano*. Si no encuentra nada con ese nombre, pulsa Intro o **Filtrar personas por «…»**, y tu Machine configurará los filtros por ti. Aparecerán sobre la lista como cualquier otro filtro, para que veas qué ha entendido.

Si no se puede filtrar por algo o no hay coincidencias en tu Graph, te lo dirá en una línea y aplicará el resto. Una nueva descripción sustituye los filtros que ya tenías. En **Equipo**, y sin un modelo, el campo solo sirve para buscar.

El modelo recibe tu frase y los valores de filtro que tengas, como tus sectores, etiquetas y tableros. Nunca recibe las personas, organizaciones ni proyectos de la lista.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, por ejemplo, **Hoy se han actualizado 4 personas**. Tócala para ver quién y qué ha cambiado. Al abrir un nombre, verás su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y tarjeta del tablero que haya cambiado hoy. Solo cuenta los cambios de tu Machine desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce los resultados de la lista. Cada lista tiene sus propios filtros.

- Personas: cargo, qué es para ti, organización, sector, país, ciudad, cercanía, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Organizaciones: sector, especialidad, qué es para ti, tamaño, país, ciudad, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Proyectos: propietario, tablero, fase, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

**Cargo**, **Qué es para ti** y **Ciudad** admiten varias palabras separadas por comas, como *fundador, CEO*. El sector de una persona es el de su organización. Lo mismo ocurre con el país y la ciudad si no se conocen los suyos. **En contacto desde** y **Sin contacto desde** admiten una fecha.

Los filtros que hayas elegido aparecen sobre la lista. Toca uno para cambiarlo, **×** para quitarlo o **Borrar** para eliminarlos todos. En Proyectos, la lista y el tablero comparten un mismo filtro. En el móvil, se abre como una hoja.

El menú de ordenación sirve para ordenar la lista. Personas y Organizaciones se pueden ordenar por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se pueden ordenar por última actividad, nombre, fase, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como hoja de cálculo.

## Campos y etiquetas

En **Campos**, en la página de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro guarda el cambio, **Cancelar** o Escape lo descarta y **Quitar** lo borra.

**Gestionar campos** (**Añadir un campo** si no hay ninguno) permite añadir o quitar campos de todos los registros de ese tipo. **Nuevo campo** añade uno: de texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio. **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las etiquetas de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su procedencia: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y el año si lo sabes (en ese caso, también aparece su edad).

El dato que añadas tú tiene prioridad sobre todas las fuentes y se conserva. **Quitar** lo elimina. No volverá a aparecer desde un contacto o una importación.

Si no hay ningún cumpleaños, puedes añadirlo con **Añadir cumpleaños**, en **Campos**. La rutina de cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, aunque el registro sea compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine deduce cuál es cada una a partir de los encabezados y su contenido. Puedes cambiar cualquiera. Cuando el modelo está disponible, también las revisa y da una breve explicación cuando no tiene claro algo. Solo ve los encabezados, algunos valores de cada columna y las celdas que no ha podido leer según las reglas.
2. Revisa las correcciones. **Revisar** las muestra antes y después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en direcciones de correo (gmial.com), sitios web convertidos en su dominio, fechas y valores en cualquier formato («12k €» se convierte en 12000), varias etiquetas en una celda, una fase escrita de otra manera y la misma fila duplicada. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila se clasifica como nueva, coincidente con un registro de tu Graph o ignorada, y se indica el motivo. Una persona coincide por correo (o, si no hay, por nombre y organización); una organización, por sitio web o nombre; y un proyecto, por nombre.
4. **Importar** añade los registros nuevos y completa los coincidentes. Las celdas vacías no cambian nada.

Pulsa **Deshacer** justo después o **Deshacer la última importación**, debajo del menú de ordenación, para revertir la última importación, siempre que esos registros no hayan cambiado desde entonces. Si se sobrescribiría una corrección posterior, te explicará el motivo. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en **Contigo**, en su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo tus registros. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a **Mío**, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite limitar los resultados según quién los haya compartido, una organización (Personas) o el estado (Proyectos). Lo que añadas ahí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas. Los datos de ellos también aparecen en la tuya. Cada conversación indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros lo cuentan una sola vez. Pasa el cursor o toca la lista abreviada de **vía** para ver quién lo ha compartido.
