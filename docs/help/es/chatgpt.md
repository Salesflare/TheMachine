---
title: ChatGPT
area: connections
summary: Inicia sesión con ChatGPT para usar tu Machine con tu plan de ChatGPT e importar tus habilidades de ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## Para qué sirve

Inicia sesión con ChatGPT y tu Machine leerá y redactará con ChatGPT usando tu propio plan. The Machine no tiene una IA propia: las solicitudes van directamente a OpenAI, con tu cuenta y según sus condiciones.

## Iniciar sesión

Si usas una Machine alojada, pulsa **Inicia sesión con ChatGPT** en la página de configuración y escribe en ChatGPT el código que aparece. ¿Has cerrado sesión? Pulsa **Volver a conectar con ChatGPT**.

¿OpenAI rechaza el código? Abre tus [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security), desplázate hasta el final y activa el interruptor «Permitir iniciar sesión con un código de dispositivo en Codex, Excel, PowerPoint y Word». Después, vuelve a escribir el código.

¿No ves ese interruptor? Tienes un plan de trabajo: consulta la sección siguiente.

En tu propio ordenador, ejecuta `openclaw models auth login` en un terminal.

## Planes de trabajo

En ChatGPT Business, Enterprise o Edu, el espacio de trabajo decide si los miembros pueden iniciar sesión con un código. Hasta que lo permita, la página de OpenAI te pedirá que contactes con el administrador del espacio de trabajo y el código de la página de configuración caducará.

El propietario o el administrador del espacio de trabajo puede activar esta opción en ChatGPT:

1. Abre [Ajustes del espacio de trabajo, Permisos y roles](https://chatgpt.com/admin/permissions).
2. Busca «Codex Local» (en algunos espacios de trabajo, «Codex and Work Local»).
3. Activa «Permitir que los miembros usen Codex localmente» (o «Permitir que los miembros usen Codex and Work localmente») y «Permitir la autenticación con código de dispositivo para Codex CLI».

Después, pulsa **Generar un código nuevo** en la página de configuración. ¿No eres administrador? Envíale estos pasos. Mientras tanto, pulsa **Usar la IA incluida en su lugar** debajo del código (o **Usar la IA incluida** cuando caduque) para empezar sin iniciar sesión. Más adelante puedes cambiar a ChatGPT.

## Límites de uso

Los planes de ChatGPT tienen un límite de 5 horas y otro semanal. En **Ajustes**, **Modelo** puedes ver cuánto has usado de cada límite y cuándo se restablece. El trabajo en segundo plano se pausa mucho antes de alcanzar un límite para dejar margen para tus propios chats. Cuando se alcanza un límite, la parte superior del panel indica cuándo se restablece. Consulta [Modelo](model.md).

## Importar tus habilidades de ChatGPT

En **Ajustes**, **Habilidades**, pulsa **Importar**, elige **De ChatGPT** y pulsa **Buscar mis habilidades**. Solo se importan las instrucciones. Consulta [Habilidades](skills.md).

## Quitar ChatGPT

Elige otro modelo en la página de configuración (o, si usas tu propio ordenador, inicia sesión en otro proveedor de la misma forma). Para revocar el acceso desde OpenAI, cierra la sesión en los ajustes de seguridad de ChatGPT.
