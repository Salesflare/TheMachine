---
title: Tareas recurrentes
area: cards
summary: Tareas que vuelven con cierta frecuencia, como hacer la nómina el primer lunes. Solo hay una abierta a la vez.
covers: recurring
code: machine/todos/recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: 430e3aaeaf04fea6
---
## Crear una

En **Nueva tarea**, elige **Se repite** y la frecuencia: **Diario**, **Entre semana**, semanalmente, cada mes en una fecha o un día de la semana, como el primer lunes, o cada año. **Personalizado…** te permite escribirlo con tus propias palabras y en tu idioma, por ejemplo, cada 2 semanas o el último viernes de cada mes.

También puedes decirlo directamente: «haz la nómina el primer lunes de cada mes» en Nueva tarea o en Hablar, y se creará una tarea recurrente.

Si eliges el día 31 de cada mes, la tarea se mantiene en esa fecha. En los meses que no tienen día 31, se usa el último día del mes.

También puedes usar días laborables: «envía las facturas el segundo día laborable de cada mes» o «cierra las cuentas el último día laborable del mes». Un día laborable es de lunes a viernes, sin contar los festivos nacionales de tu país.

Si la frase no está clara, como «cada segundo día laborable» (¿el segundo día del mes o un día sí y otro no?), la tarea conserva todas tus palabras y no se repite. Elige **Se repite** para configurarla.

Para una tarea que ya tienes, elige **Repetir…** en **…**, o di «tengo que hacer esto cada semana» en su chat. Si quieres que The Machine haga el trabajo cada vez, al pedírselo se crea una [rutina](routines.md).

## Cómo se repite

La tarea muestra una línea breve, como «Se repite cada semana los lunes», o simplemente «Semanalmente» junto a la fecha de vencimiento. En **Detalles** aparece la frecuencia completa. Solo hay una tarea abierta a la vez: la siguiente aparece en su fecha cuando esta se marca como hecha o como no necesaria.

Las tareas que se pasan de fecha no se acumulan. La tarea sigue abierta e indica cuántas fechas se han pasado. Cuando la terminas, la siguiente aparece en la próxima fecha, contando desde hoy.

Si pospones la tarea, solo cambias la fecha de esta. La frecuencia sigue igual.

¿La has terminado antes de la fecha? Cuenta como la que toca ahora, y en esa fecha sigue llegando la del periodo siguiente.

Cada tarea se prepara como cualquier otra, teniendo en cuenta cómo fue la anterior.

También recuerda cómo se hace: los pasos que preparó y lo que corregiste, para que no tengas que repetirlos la próxima vez. En su chat aparece **Guardado cómo hacerlo la próxima vez**, con las opciones **Editar** y **Deshacer**. Nunca envía nada por su cuenta.

## Cambiar o detener la repetición

En su chat también puedes indicarle una fecha final: «hasta el día 15». Toca la línea «Se repite» de la tarea para elegir otra frecuencia, **Omitir esta** (se cierra esta tarea y la siguiente aparece en su fecha) o **Dejar de repetir**. También puedes decir «deja de repetir» en su chat. Si detienes la repetición, la tarea abierta se mantiene; solo dejan de aparecer las siguientes.

## Sugerencias

Cuando tu Machine se entera de algo que haces por tu cuenta con cierta regularidad, o ve que completas la misma tarea según un horario fijo, te pregunta una sola vez: **¿Hacer de esto una tarea recurrente?** **Hacerla recurrente** o **No, gracias**.

Solo pregunta por una tarea que podrías olvidar y marcar como hecha, como **Pagar a la persona que limpia**. Un hábito, un trayecto al trabajo, una cita o una clase no cuentan. Tampoco las condiciones de un acuerdo, un cargo o una suscripción que se renueva automáticamente, ni lo que hace otra persona. Nunca crea una por su cuenta ni envía nada por su cuenta.
