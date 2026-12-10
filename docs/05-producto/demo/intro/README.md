# Intro narrada del Final regular (9/12)

| | |
|---|---|
| **Video** | [`intro-fraudlens.mp4`](../intro-fraudlens.mp4) · 39,6 s · 1920×1080 · H.264 + AAC |
| **Estado** | ✅ **Aprobado por FM** (2026-12-07) |
| **Uso** | Abre la presentación del Final y reemplaza las slides de apertura y problema. Cuenta dentro de los 8 minutos *(FM, 2026-12-07)* |
| **Guion** | Aprobado por FM: versión con porcentajes y sin la mención del BCRA *(FM, 2026-12-07)* |
| **Voz** | Generada por **FM** con ElevenLabs (voz "Alberto Rodríguez — Serious Narrative") |
| **Música** | "Digital Technology", de atlasaudio (archivo `atlasaudio-digital-technology-617560.mp3`, aportado por FM). Descargada de **Pixabay**, con licencia de uso libre *(FM, 2026-12-10)* |
| **Animación y edición** | Claude Code: escenas en HTML con IBM Plex Sans, capturadas cuadro a cuadro con Playwright y codificadas con ffmpeg |
| **Ticket** | ⬜ |

## Escenas

| # | Tiempo | Qué se ve |
|---|---|---|
| 1 | 0 – 8,8 s | "En un mundo que no espera a nadie, un pago se aprueba en segundos." Entran tres pagos aprobados y uno de $ 850.000 pasa a "● Era fraude" |
| 2 | 8,8 – 12,4 s | "Reglas fijas: ven lo conocido, no lo nuevo." Una transacción con un patrón nuevo pasa sin control |
| 3 | 12,4 – 26,8 s | "Le preguntamos a usuarios de billeteras y bancos": 68 % dice que lo peor es que le aprueben una operación que no hizo; 75 % no recibió una explicación clara |
| 4 | 26,8 – 34,4 s | "FraudLens complementa tu antifraude": transacción → inteligencia artificial → "● Rechazada" con tres motivos |
| 5 | 34,4 s – final | Logo y "Frená el fraude antes de que ocurra." |

Los cortes se ubicaron en las pausas de la voz, detectadas por silencio.

> **Decisión de FM (2026-12-07):** en pantalla **no se muestra la cantidad de respuestas** de la
> encuesta. Si el docente la pregunta, se responde con el dato real
> ([`encuesta-perfil-c-analisis.md`](../../encuesta-perfil-c-analisis.md)).

## Cómo regenerarlo

1. Copiá en esta carpeta la voz (`voz.mp3`) y la música (`musica.mp3`). No están en el repo: `.gitignore` excluye el audio.
2. Generá los cuadros. Necesitás Node con Playwright:

   ```bash
   node render.js 39.6
   ```

3. Mezclá el audio y codificá el video:

   ```bash
   ffmpeg -i voz.mp3 -ss 26 -t 39.6 -i musica.mp3 -filter_complex "[1:a]afade=t=in:st=0:d=1.2,volume='if(lt(t,37.9),0.16,0.16+0.5*min((t-37.9)/0.6,1))':eval=frame,afade=t=out:st=38.4:d=1.2[m];[0:a]apad=whole_dur=39.6[v];[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11[a]" -map "[a]" -ar 48000 mezcla.wav
   ffmpeg -framerate 30 -i frames/%05d.jpg -i mezcla.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest ../intro-fraudlens.mp4
   ```

`escena.html` toma la fuente de [`identidad/fuentes/`](../../identidad/fuentes/) y los logos de [`identidad/logo/`](../../identidad/logo/).
