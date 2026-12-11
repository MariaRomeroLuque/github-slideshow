# Notas de voz de WhatsApp → bandejas

Plugin de Claude que escucha por ti las notas de voz de WhatsApp Web, las transcribe y deja cada cosa en su sitio:

- **Calendario de Outlook (UFV)**: citas con día y hora ya acordados.
- **Respuesta en WhatsApp**: borrador en el chat, con tu estilo, **sin enviar**.
- **Tribu CFi**: tareas que te piden.
- **Email**: borrador sin enviar si te piden escribir a alguien.
- **Resumen**: qué te ha dicho cada uno y qué tienes que decidir tú.

## Requisitos
- Claude con la extensión **Claude in Chrome** y WhatsApp Web abierto en Chrome.
- Sesión iniciada en Outlook web con la cuenta de la UFV.
- Python 3 con `faster-whisper` (`pip install faster-whisper`). La transcripción se hace en tu ordenador; la primera vez descarga el modelo (~500 MB).

## Instalación
En Claude Code:
```
/plugin marketplace add MariaRomeroLuque/github-slideshow
/plugin install notas-de-voz-whatsapp@plugins-maria
```

## Uso
- `/notas-voz` → procesa los audios de las últimas 24 h.
- `/notas-voz Ceci Capilla` → solo ese chat.
- O simplemente: "transcríbeme los audios de WhatsApp".

## Lo que nunca hace
Enviar mensajes o emails, invitar a nadie a un evento, borrar chats o audios.
