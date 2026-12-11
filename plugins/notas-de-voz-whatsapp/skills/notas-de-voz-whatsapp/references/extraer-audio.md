# Sacar el audio de una nota de voz en WhatsApp Web

Prueba los métodos en este orden. En cuanto uno funcione, úsalo para el resto de audios.

## Método 0: transcripción de WhatsApp
Si debajo de la nota de voz aparece "Transcripción" / "Ver transcripción" (o la opción está en el menú del mensaje), úsala y lee el texto con get_page_text. No hace falta descargar nada. Revisa que la transcripción tenga sentido; si está vacía o es un idioma raro, pasa al método 1.

## Método 1: menú "Descargar"
1. Pasa el ratón por encima de la nota de voz: aparece una flechita (⌄) arriba a la derecha de la burbuja.
2. Clic en la flechita → "Descargar".
3. El archivo llega a la carpeta de Descargas con un nombre tipo `WhatsApp Ptt 2026-12-11 at 10.15.03.ogg` o `WhatsApp Audio ....ogg`.
4. Apunta en una lista: archivo ↔ chat ↔ hora del mensaje. Lo necesitarás para repartir el contenido.

## Método 2: capturar el audio con JavaScript (si no hay "Descargar")
Ejecuta esto una vez en la pestaña de WhatsApp Web (javascript_tool). Instala un "grabador" que guarda los audios que WhatsApp reproduce:

```js
(() => {
  if (window.__notasVoz) return 'ya instalado';
  window.__notasVoz = [];
  const original = URL.createObjectURL;
  URL.createObjectURL = function (obj) {
    const url = original.apply(this, arguments);
    if (obj instanceof Blob && /audio|ogg|opus/.test(obj.type)) window.__notasVoz.push({ url, blob: obj });
    return url;
  };
  return 'instalado';
})();
```

Después, para cada nota de voz: pulsa ▶ (play), espera 1-2 segundos, pulsa pausa, y ejecuta esto cambiando el nombre (usa contacto y hora, sin espacios raros):

```js
(() => {
  const ultimo = window.__notasVoz.at(-1);
  if (!ultimo) return 'no se ha capturado audio: vuelve a pulsar play';
  const a = document.createElement('a');
  a.href = ultimo.url;
  a.download = 'notavoz_NOMBRE-CONTACTO_HHMM.ogg';
  document.body.appendChild(a); a.click(); a.remove();
  return 'descargado (' + Math.round(ultimo.blob.size / 1024) + ' KB)';
})();
```

Reproducir la nota la marca como escuchada (el tic se pone azul para la otra persona). Avísalo en el resumen si has usado este método.

## Si nada funciona
No inventes el contenido. Pon en el resumen: "No he podido sacar el audio de [contacto] de [hora]" y, si hay que responder, deja el borrador con [COMPLETAR: respuesta al audio de X:XX].
