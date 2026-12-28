---
title: ChatGPT
area: connections
summary: Inicia sesión con ChatGPT para usar tu Machine con tu plan de ChatGPT e importar tus habilidades de ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## Para qué sirve

Inicia sesión con ChatGPT para que tu Machine lea y redacte con ChatGPT, usando tu propio plan. No entrenamos modelos de IA: las solicitudes van directamente a OpenAI, con tu cuenta y según sus condiciones.

## Iniciar sesión

En una Machine alojada, pulsa **Iniciar sesión con ChatGPT** en la página de configuración.

¿Se ha cerrado la sesión más adelante? Pulsa **Volver a iniciar sesión** en la parte superior de Tareas o en el correo o mensaje de Telegram correspondiente. Todo ocurre en una sola ventana: pulsa **Copiar el código y abrir OpenAI**, pega el código allí y vuelve. Tu Machine hará una pregunta breve a ChatGPT y te dirá si funciona. Si el código caduca, pulsa **Pedir un código nuevo**. La sesión anterior seguirá activa hasta que se apruebe la nueva.

¿Una tarjeta en la parte superior de Tareas te pide que pulses **Iniciar sesión con ChatGPT**? Este método no usa códigos. En la app de The Machine, confirma en la página de ChatGPT y vuelve. En un navegador, esa página termina en otra que no se abre: copia su dirección, vuelve y pulsa **Pega la dirección**. Necesitas un plan de pago.

Si elegiste la IA incluida, seguirá haciendo el trabajo. Pulsa **Usar tu ChatGPT** para cambiar.

La primera vez:

**Paso 1.** Abre [Ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Al final de la página, activa «**Permitir iniciar sesión con un código de dispositivo en Codex, Excel, PowerPoint y Word**». Si ya está activado, ve al paso 2. ¿No lo ves? Tienes un plan de trabajo. Consulta la sección de abajo.

**Paso 2.** Pulsa **Copiar el código y abrir OpenAI** y pega allí el código. Si más adelante OpenAI rechaza el código, en **¿OpenAI rechaza el código?** encontrarás las mismas opciones. ¿Prefieres no usar ChatGPT? Pulsa **Usar otra opción**.

¿Sigues esperando después de un minuto? Vuelve a comprobar la opción en [Ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Si el código caduca, pulsa **Código nuevo**.

Si la página ofrece **Usar la IA incluida**, púlsalo para empezar sin iniciar sesión. La IA incluida funciona con Microsoft Azure OpenAI. También es posible que las solicitudes se procesen fuera de la UE. El código seguirá disponible en **Conectar también ChatGPT**: apruébalo y ChatGPT tomará el relevo. Si caduca, la IA incluida seguirá funcionando y podrás obtener un código nuevo.

En tu propio ordenador, pulsa **Continuar con ChatGPT** en **Ajustes**, **Modelo**. Si tu Machine funciona con OpenClaw, ejecuta `openclaw models auth login` en un terminal.

## Planes de trabajo

Con ChatGPT Business, Enterprise o Edu, el espacio de trabajo decide si sus miembros pueden iniciar sesión con un código. Mientras no lo permita, la página de OpenAI te pedirá que contactes con el administrador del espacio de trabajo y el código de la página de configuración caducará.

El propietario o administrador del espacio de trabajo puede activar esta opción en ChatGPT:

1. Abre [Ajustes del espacio de trabajo, Permisos y roles](https://chatgpt.com/admin/permissions).
2. Busca «Codex Local» (en algunos espacios de trabajo, «Codex and Work Local»).
3. Activa «**Permitir que los miembros usen Codex localmente**» (o «**Permitir que los miembros usen Codex y Work localmente**») y «**Activar la autenticación con código de dispositivo para Codex CLI**».

Después, introduce el código o pulsa **Código nuevo** si ha caducado. ¿No eres administrador? Envíale estos pasos. Mientras tanto, **Usar la IA incluida** te permite empezar sin iniciar sesión, si aparece en tu página de configuración.

## Límites de uso

Los planes de ChatGPT tienen un límite de 5 horas y otro semanal. En **Ajustes**, **Modelo** puedes ver cuánto has usado de cada límite y cuándo se restablece. El trabajo en segundo plano se pausa bastante antes de llegar al límite para dejar espacio para tus propios chats. Cuando se alcanza un límite, en la parte superior del panel se indica cuándo se restablece. Consulta [Modelo](model.md).

## Importar tus habilidades de ChatGPT

En **Aprendizaje**, **Habilidades**, pulsa **Importar**, elige **De ChatGPT** y pulsa **Buscar mis habilidades**. Solo se importan las instrucciones. Consulta [Habilidades](skills.md).

## Quitar ChatGPT

Elige otro modelo en la página de configuración o, si usas tu propio ordenador, inicia sesión con otro proveedor de la misma forma. Para revocar el acceso desde OpenAI, cierra la sesión en los ajustes de seguridad de ChatGPT.
