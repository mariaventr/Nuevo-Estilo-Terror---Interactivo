# Storyboard Técnico Remotion — *El técnico del ascensor* (Parte 1)

**Parámetros globales:** `1080x1920` · `30 fps` · `~188 s` · **`62 planos`** · plano medio **`3.03 s`** (`~19.8 cortes/min`) · 100% **React + SVG cut-out** (cero generador de imágenes).

## Bloque de estilo fijo (aplicar a TODOS los planos)
```text
[BLOQUE DE ESTILO FIJO]: 2D cut-out vectorial en Remotion (1080x1920, 30fps), contornos finos (2px #161114), sombreado degradado suave tipo aerógrafo + grano feTurbulence sutil (0.05), contraste frío nocturno (#0F1219 / #26323B / #414960) contra cálido cabina (#946D53 / #CF8F69 / #DFC091), viñeteo radial oscuro, HUD tabular nítido en español.
[QUÉ EVITAR]: sin trazos gruesos de cómic, sin neón fuera de paleta, sin gore gráfico, sin nombres/caras recicladas de referencias ni de la saga Sofía y Mila, cero texto en inglés.
```

## Tabla de planos (resumen por bloques · 62 planos totales)

| Planos | Tiempo (s) | Acción / Escena (3 capas) | Encuadre | Cámara / FX | Texto / HUD | Audio (Voz · Emoción · SFX) |
| --- | --- | --- | --- | --- | --- | --- |
| P01–P02 | `0.0–6.0` | Cabina cerrada, Clara pulsa `EMERGENCIA`; comentario TikTok blanco arriba | Plano medio frontal | Push-in `+14%`, parpadeo luz cálida | Badge `ASCENSOR 03:07` · Sub: `03:07 AM` / `EMERGENCIA` | `relator_terror` (`suspense`) · zumbido ascensor + *beep* |
| P03–P05 | `6.0–15.0` | Intercom metálico en primer plano, onda sonora verde/ámbar; corte a Clara alerta | Inserto → primer plano | Push-in `+12%` en intercom, `blink` | Sub: `VECINA DEL 6B` (amarillo `#F5C542`) | `autoridad` (`calm`) → `relator_terror` (`dread`) · clic radio |
| P06–P09 | `15.0–27.0` | Clara mira a la cámara; luego silueta del intercom y rostro de Clara en sospecha | Primer plano simétrico | Micro-deriva Y (`±3 px`) | Sub: `NUNCA DIJISTE` / `TU PISO` (`#E5484D`) | `mujer_nueva` (`whisper`) → `autoridad` (`calm`) |
| P10–P14 | `27.0–42.0` | Luz parpadea, reflejo en espejo con rayado **`NO BAJES`** en esquina inferior izquierda | Inserto espejo + Clara | Flash oscuro `5 frames` → push-in `+22%` al rayado | Sub: `NO BAJES` (`#E5484D`) | `relator_terror` (`dread`) · caída energía `1.0 s` → chispazo |
| P15–P19 | `42.0–57.0` | Badge cambia a `RESCATE 3:40`; vista hacia rejilla del techo; algo golpea | Contrapicado | Push-in `+10%`, leve shake Y (`±4 px` en golpes) | Badge `RESCATE 3:40` · Onomatopeya `CLANC.` | `relator_terror` (`suspense`) · 2 golpes metálicos secos |
| P20–P24 | `57.0–72.0` | Llave vieja con cinta roja cae a cámara lenta; inserto etiqueta **`SÓTANO -2`** | Inserto cenital | Slow-mo simulado + push-in `+25%` a la etiqueta | Sub: `SÓTANO -2` (`#E5484D`) | `relator_terror` (`shock`) → `mujer_nueva` (`fear`) · tintineo metal |
| P25–P29 | `72.0–87.0` | Intercom tranquiliza; Clara enciende linterna fría del celular hacia la rendija | Medio → contrapicado | Haz de luz `#D3C6B8` barriendo el techo | Sub: `LINTERNA` / `ARRIBA` | `autoridad` (`calm`) → `relator_terror` (`suspense`) |
| P30–P35 | `87.0–105.0` | **Pista clave:** botas negras completamente limpias en el hueco + borde de etiqueta blanca | Inserto cerrado | Push-in `+20%`, pausa de tensión | Sub: `CERO GRASA` (`#F5C542`) / `NUEVAS` | `relator_terror` (`dread`) · caída energía `0.8 s` |
| P36–P39 | `105.0–117.0` | Intercom: *"apague el panel"* → tarjeta gráfica de regla numerada con tachado rojo `X` | UI / primer plano | `strokeDashoffset` tachando `APAGAR PANEL` | **`REGLA N.º 4`** (dorado) · `X` roja `#E53935` | `autoridad` (`calm`) → `relator_terror` (`dread`) |
| P40–P43 | `117.0–129.0` | **Conteo `3 · 2 · 1` gigante rojo** sobre el rostro tenso de Clara + tirón brutal | Primer plano + shake | Blackout `4 frames` → shake vertical `±12 px` | **`3` · `2` · `1`** (`#E5484D`) | `relator_terror` (`shock`) · **pico `+14 dB` golpe cable** |
| P44–P48 | `129.0–144.0` | Display numérico baja `4 → 3`; badge acelera a `RESCATE 0:45`; Clara con lágrimas | Inserto panel + rostro | Push-in `+15%`, sirena/luz roja intermitente | Badge `RESCATE 0:45` · Sub: `NO PARA EN EL 1` | `relator_terror` (`dread`) · zumbido grave en descenso |
| P49–P52 | `144.0–156.0` | Pared lateral metálica; Clara gira la cabeza en shock al oír voz pegada al oído | Perfil → ojo abierto | Whip-pan corto (`0.3 s`) + zoom `+18%` | Sub: `NO MIRES ARRIBA` / `6B` | `susurro_masculino` (`whisper`) · binaural seco |
| P53–P56 | `156.0–168.0` | Palanca roja **`FRENO MANUAL`** en primer plano; radio superior golpea trampilla | Inserto + contrapicado | Push-in `+15%` a la palanca | Sub: `FRENO MANUAL` (`#E5484D`) · `20 SEG` | `juan` (`fear`) con filtro radio · golpes techo |
| P57–P59 | `168.0–177.0` | **Giro:** reflejo en el metal muestra la bota limpia quieta arriba + radio real abajo | Split / inserto rápido | Flash frío azul `#2A3756` (`4 frames`) | Sub: `PLANTA BAJA` (`#F5C542`) | `juan` (`dread`) · estática + caída `1.0 s` |
| P60–P62 | `177.0–188.0` | Display cruza `PISO 2`; Clara mira cámara y se congelan dos botones interactivos | Frontal simétrico | Zoom-out leve a encuadre UI | **`A` ABRIR LA TRAMPILLA** / **`B` FORZAR FRENO AL 1** | `relator_terror` (`suspense`) · latido + corte limpio |

## Notas de mezcla de audio
- **Cama continua:** drone metálico grave + leve zumbido eléctrico (`-26 dBFS`), sin silencios absolutos (`0%` silencio).
- **Caídas antes de picos:** `P13` (`-0.8 s` → chispazo espejo), `P34` (`-0.8 s` → regla 4), `P42` (`-1.2 s` → tirón cable **`+14 dB`**), `P58` (`-1.0 s` → revelación radio real).
- **Subtítulos:** `Montserrat Black`, `MAYÚSCULAS`, `1–4` palabras por bloque, borde negro `6 px`, palabra clave en `#F5C542` o `#E5484D` según la tabla.
