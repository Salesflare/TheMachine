---
title: El Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre actualizados automáticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 4a4a2a634b015461
---
Tu Machine crea un mapa de las personas con las que tienes contacto y de lo que ocurre, a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que tienes contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que ocurre, en tableros con etapas, como las oportunidades de un CRM.

Tus propios cambios aparecen de inmediato. Las personas nuevas, los mensajes nuevos en sus cronologías y los detalles consultados aparecen en un plazo de 30 minutos.

## Volver a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te devuelve al mismo filtro, a la conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y, después, los demás en **En otras partes de tu Graph**.

También puedes describir en tu idioma a quién o qué buscas: *fundadores de empresas de software en Bélgica con quienes no hablo desde el verano*. Si no encuentra nada con ese nombre, pulsa Intro o **Filtrar personas por «…»** y tu Machine configurará los filtros. Aparecerán encima de la lista como cualquier otro filtro, para que veas qué ha entendido.

Si no puede filtrar por algo o no encuentra coincidencias en tu Graph, te lo dirá en una línea y aplicará el resto. Una descripción nueva sustituye los filtros que ya tenías. En **Equipo**, y si no hay ningún modelo disponible, el campo solo sirve para buscar.

El modelo recibe tu frase y los valores de los filtros que tienes, como sectores, etiquetas y tableros. Nunca recibe las personas, organizaciones ni proyectos de la lista.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, por ejemplo, **4 personas actualizadas hoy**. Púlsala para ver quién y qué ha cambiado. Al abrir un nombre, irás a su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y tarjeta del tablero que haya cambiado hoy. Solo cuenta los cambios de tu Machine, desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros.

- Personas: cargo, qué es para ti, organización, sector, país, ciudad, cercanía, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Organizaciones: sector, especialidad, qué es para ti, tamaño, país, ciudad, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Proyectos: propietario, tablero, etapa, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

**Cargo**, **Qué es para ti** y **Ciudad** admiten varias palabras separadas por comas, como *fundador, CEO*. El sector de una persona es el de su organización. Lo mismo ocurre con el país y la ciudad si no se conocen los suyos. **En contacto desde** y **Sin contacto desde** admiten una fecha.

Los filtros que has elegido aparecen encima de la lista. Pulsa uno para cambiarlo, **×** para quitarlo o **Borrar** para eliminarlos todos. En Proyectos, la lista y el tablero comparten los mismos filtros. En el móvil, se abren en una hoja.

El menú de ordenación organiza la lista. Personas y Organizaciones se ordenan por cercanía, por contacto más reciente o más antiguo, y por nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordena por última actividad, nombre, etapa, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro guarda el cambio, **Cancelar** o Escape lo descarta y **Quitar** lo vacía.

**Gestionar campos** (**Añadir un campo** si aún no hay ninguno) añade o quita campos de todos los registros de ese tipo. **Campo nuevo** añade uno: de texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y también el año si lo sabes (en ese caso, también aparece su edad).

El dato que añades tú tiene prioridad sobre todas las fuentes y se conserva. **Quitar** lo elimina; ni un contacto ni una importación volverán a añadirlo.

Si no tiene uno, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina de cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine deduce qué contiene cada una a partir de los encabezados y su contenido; puedes cambiar cualquiera. Si hay un modelo disponible, también las revisa y explica brevemente cuando no está seguro. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no pudieron leer.
2. Revisa las correcciones. **Revisar** las muestra con el antes y el después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores tipográficos en correos (gmial.com), sitios web convertidos a su dominio, fechas y valores en cualquier formato («12.000 €» es 12000), varias etiquetas en una celda, una etapa escrita de otra forma y la misma fila duplicada. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila es nueva, coincide con una que ya está en tu Graph o se omite, con una explicación. Una persona coincide por correo (o, si no, por nombre y organización); una organización, por sitio web o nombre; un proyecto, por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer** justo después, o **Deshacer la última importación** en el menú de ordenación, revierte la última importación si esos registros no han cambiado desde entonces. Si al hacerlo se sobrescribiera una corrección posterior, te explicará el motivo. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en «Contigo» en su página. Eres tú, salvo que elijas a alguien de tu Fleet de trabajo. **Propietario** en Filtrar muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mío, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite limitarlo según quién lo haya compartido, una organización (Personas) o el estado (Proyectos). Lo que añadas ahí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas. Lo que ellos añaden también aparece en la tuya. Cada hilo indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros solo lo cuentan una vez. Pasa el cursor o pulsa la lista abreviada de **via** para ver quién lo ha compartido.
