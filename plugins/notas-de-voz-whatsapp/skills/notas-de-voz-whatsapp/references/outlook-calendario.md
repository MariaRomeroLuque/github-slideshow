# Crear un evento en el calendario de Outlook (cuenta UFV)

Se hace en Chrome con Outlook web; la cuenta de la UFV ya debería tener la sesión iniciada. Si pide iniciar sesión o doble factor, para y díselo a María.

## Forma rápida: enlace precargado
Abre en una pestaña nueva esta URL, con los valores codificados para URL (encodeURIComponent):

```
https://outlook.office.com/calendar/deeplink/compose?subject=TITULO&startdt=2026-12-15T17:00:00&enddt=2026-12-15T18:00:00&location=LUGAR&body=NOTAS
```

- `startdt` / `enddt`: hora local de Madrid, formato `AAAA-MM-DDTHH:MM:SS`.
- Evento de día entero: añade `&allday=true` y pon solo la fecha.
- Se abre el formulario de evento ya relleno. Comprueba título, fecha y hora con una captura y pulsa **Guardar**.
- Nunca rellenes el campo de asistentes ni pulses "Enviar".

## Si el enlace no funciona
1. Ve a https://outlook.office.com/calendar/.
2. "Nuevo evento" → rellena título, fecha, hora de inicio y fin, ubicación y la descripción.
3. Guardar.

## Comprobar choques
Antes de guardar, abre la vista de ese día (https://outlook.office.com/calendar/view/day/AAAA/MM/DD) y lee los eventos con get_page_text.

## Comprobar que se guardó
Vuelve a la vista del día y confirma que el evento aparece a la hora correcta. Cierra la pestaña al acabar.
