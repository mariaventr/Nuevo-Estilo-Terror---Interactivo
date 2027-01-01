# Biblia de estilo — Terror Cut-Out 2D (Interactivo + Micro-historia)

Análisis comparativo de los 3 videos de referencia en esta carpeta:
- **V1**: `Fake police. Part 3.mp4` (189.41 s — serie interactiva con narración)
- **V2**: `There's a paramedic at your door. You never called one.mp4` (333.72 s — serie interactiva con narración)
- **V3**: `Whatever you do, don't smile  (true story, 1815).mp4` (60.43 s — micro-historia de terror histórico)

Etiquetas: **`FIJO`** (en los 3 videos), **`VARIABLE`** (cambia según formato/episodio), **`DUDOSO`** (solo 1 video o no verificable solo desde fotogramas).

> **Nota de método:** Todo lo visual, de texto, cortes, paleta y envolvente de audio proviene de los archivos en `analisis/` (hojas `_hoja`, `_planos`, `_datos.txt` y `.srt`). El género/BPM exacto de la música y el timbre/acento de la voz no se infieren desde fotogramas y quedan marcados como pendientes de confirmar con el usuario.

---

## 1. Formato
| Rasgo | Valor observado | Estado |
| --- | --- | --- |
| Relación de aspecto | `9:16` vertical (`576x1024`) | **FIJO** |
| FPS | `30.00 fps (30/1)` | **FIJO** |
| Plataforma objetivo | TikTok / Reels / Shorts (vertical, comentarios integrados en pantalla en V1 y V2) | **FIJO** |
| Duración total | V1: `189.41 s` (3:09) · V2: `333.72 s` (5:34) · V3: `60.43 s` (1:00) | **VARIABLE** (larga 3–5.5 min para interactivos; ~60 s para datos históricos) |

---

## 2. Estructura narrativa

### A) Serie interactiva (V1 y V2 — `VARIABLE` respecto a V3, `FIJO` dentro de la línea interactiva)
| Bloque | V1 (`189 s`) | V2 (`334 s`) | Función |
| --- | --- | --- | --- |
| Gancho inmediato | `0–8 s` | `0–12 s` | Situación de peligro doméstico/cotidiano en 2.ª persona + paradoja de autoridad (*"trust the call"* / *"nobody called an ambulance"*) + comentarios reales de la audiencia sobreimpresos |
| Señales raras | `8–45 s` | `12–50 s` | Detalles físicos imposibles (el policía sabe su nombre sin decírselo; el paramédico lleva pantuflas en la nieve y dos brazaletes `WARD 9`) |
| Llamada / código / reloj | `45–85 s` | `50–120 s` | Truco de supervivencia (código pizza al 911), contador regresivo activo en pantalla (`REAL POLICE 3:58` / `HELP 3:25`), revelación de engaño |
| Escalada + trampa física | `85–145 s` | `120–265 s` | Amenaza corta/avanza (sierra en la puerta, segundo patrullero falso), pistas en el entorno (`HELEN 5B`, caja de pizza grabada, trampilla bajo la alfombra), uso de objetos como prueba |
| Clímax + giro final | `145–183 s` | `265–325 s` | Llega ayuda "real" + twist inquietante (lista con 12 nombres nuevos en otra ciudad / el brazalete dice `PATIENT: AVA` de hace 7 años y el paramédico vuelve con botas) |
| Decisión interactiva | `183–189 s` | `325–334 s` | Pregunta directa en 2.ª persona + botones A/B en pantalla (`A OPEN IT` / `B CALL 911`, `SAY "AVA"` / `LIE`) |

### B) Micro-historia histórica (V3 — `60 s`)
| Bloque | Segundos | Función |
| --- | --- | --- |
| Gancho | `0–4 s` | Dato macabro en 1 frase + revelación visual (*"In 1815, the rich wore dead men's teeth"*) |
| Contexto | `4–15 s` | Causa-efecto rápido (azúcar → dientes podridos → marfil podrido → dientes reales) |
| Escalada / horror | `15–40 s` | Batalla de Waterloo → ladrones con alicates → hervido y ensamblado en marfil |
| Giro / advertencia | `40–48 s` | Countdown `3-2-1` + *"WHATEVER YOU DO: DON'T SMILE / TOO LATE. THEY SAW YOUR TEETH"* |
| Cierre inquietante | `48–60 s` | Evolución histórica (`1816–1865`, porcelana, museo) + pregunta abierta (*"WHOSE SMILE IS THIS?"*) |

---

## 3. Guion
| Rasgo | V1 | V2 | V3 | Estado |
| --- | --- | --- | --- | --- |
| Persona narrativa | 2.ª persona (`you`) | 2.ª persona (`you`) | 3.ª persona histórica + 2.ª en el cierre (`your teeth`) | **VARIABLE** (2.ª persona **FIJA** en interactivos) |
| Gancho en `0–3 s` | Regla/paradoja + presión social | Amenaza en la puerta + hora exacta (`2:14 AM`) | Dato histórico chocante (`1815`) | **FIJO** (gancho en <= 3 s) |
| Velocidad (SRT) | `1.92 WPS` (363 pal.) | `2.22 WPS` / `2.25` activa (741 pal.) | Audio dominado por música; historia llevada por texto en pantalla (gancho `0–4 s`: 8 pal. / `2.0 WPS`) | **FIJO** (~`1.9–2.25 WPS` cuando hay narración) |
| Largo de frase | Muy corto, seco, telegráfico (`"Silence. Three seconds."`, `"Two cars."`) | Muy corto, staccato (`"Step, drag."`, `"He cuts."`, `"Ten."`) | Micro-frases de 2–5 palabras | **FIJO** |
| Recursos repetidos | Conteo regresivo `3-2-1`; reglas numeradas (`Rule number three`); lista/nombres; pista en el escenario; voz calmada de autoridad amenazante; doble sentido del código "pizza" | Conteo regresivo; regla numerada (`Rule number 14`); trampa física + objeto revelador; llamada falsa; callback visual (*"Go back and watch"*) | Conteo regresivo `3-2-1`; onomatopeyas en pantalla (`CLICK. CLICK. CLICK.`); fecha/dato de reloj/año; cierre espejo | **FIJO**: conteos `3-2-1`, frases cortas rítmicas, pistas visuales en el entorno, ironía macabra |
| Tipo de cierre | Dilema A/B explícito en pantalla (`A OPEN IT` / `B CALL 911`) | Dilema A/B explícito (`SAY "AVA"` / `LIE`) | Pregunta abierta inquietante (sin botones) | **VARIABLE** (A/B obligatorio en nuestros videos según `historias-terror.md`) |

---

## 4. Imagen y paleta
| Rasgo | Valor observado | Estado |
| --- | --- | --- |
| Técnica | Ilustración 2D *cut-out* con contornos oscuros finos, sombreado degradado suave (aerógrafo/pincel digital) + texturas (madera, nieve, reja, ladrillo, papel, pantallas UI) | **FIJO** |
| Tono general | Oscuro: brillo medio `57.8–67.7 / 255`, píxeles oscuros `40.4–51.9%`, muy claros `1.2–1.3%` | **FIJO** |
| Saturación media | `39.7–44.1%` | **FIJO** |
| Paleta base fría (noche / exterior / peligro) | V1: `#0F1219` (35.7%), `#26323B` (34.3%), `#54656E` (9.5%) · V2: `#1F1921` (43.5%), `#5C5E70` (8.9%), `#928BA6` (5.6%) · V3: `#1E1719` (35.0%), `#414960` (15.1%) | **FIJO** |
| Paleta base cálida (interior / piel / velas / lámparas) | V1: `#704B37`, `#A48776`, `#D3C6B8` · V2: `#4E3B39`, `#946D53`, `#DFC091` · V3: `#4F3228`, `#846255`, `#CF8F69`, `#BDB7B6` | **FIJO** |
| Acentos saturados | Rojos/óxido de sangre o alerta (`#864A35`, `#865847`, `#875848`, `#573629`), azul policía/nocturno (`#1A3847`, `#2A3756`, `#283657`, `#465987`), verde-teal clínico (`#356867`) | **FIJO** |
| Iluminación | Contraste cálido-vs-frío fuerte: luz práctica cálida (vela, lámpara de aceite, interior de cabaña, salpicadero) contra exteriores azul oscuro/luna; viñeteo pronunciado en bordes; ráfagas de luz roja/azul (sirenas) y apagones repentinos en picos de miedo | **FIJO** |
| Lente y encuadres | Encuadres frontales simétricos y planos medios/primeros planos cerrados para reacciones; planos cenitales/insertos de objetos clave (celular, etiqueta `$9.99`, brazalete, caja de pizza, lista, retrovisor, dentadura) | **FIJO** |
| Textura | Grano sutil, sombreado pintado en pómulos/ojeras/pliegues, reflejos de vidrio/reja delante del rostro, chispas/nieve/polvo/aserrín animados | **FIJO** |

---

## 5. Cámara y montaje
| Rasgo | V1 | V2 | V3 | Estado |
| --- | --- | --- | --- | --- |
| Cortes totales / por min | 81 (`25.7 /min`) | 89 (`16.0 /min`) | 35 (`34.7 /min`) | **VARIABLE** (más rápido en 60 s; medio en 3–5 min) |
| Duración media de plano | `2.31 s` (mediana `1.83 s`, min `0.60 s`, max `9.57 s`) | `3.71 s` (mediana `2.58 s`, min `0.90 s`, max `23.83 s`) | `1.68 s` (mediana `1.77 s`, min `0.43 s`, max `3.27 s`) | **VARIABLE** (`1.7–3.7 s` medio) |
| Transiciones | Corte seco en mayoría; destellos/oscurecimiento rápido (blackout de susto, flashes rojos de ambulancia cada 2 s, desenfoque radial/movimiento al derrapar el coche) | Corte seco; flashes rojos/apagones con lámpara | Corte seco; oscurecimiento dramático (*"someone who doesn't need them"*) y flash frío/espejo | **FIJO** (corte seco dominante + flashes/blackouts en picos) |

---

## 6. Diseño de personajes (estilo, no identidad)
- **Proporciones** (`FIJO`): cabezas ligeramente estilizadas/grandes respecto a hombros estrechos, torso recto tipo marioneta 2D articulada; proporciones más caricaturescas/grotescas para antagonistas.
- **Cara y ojos** (`FIJO`): ojos **grandes y redondos** (iris muy visible y brillante, esclerótica blanca expuesta en miedo), cejas muy expresivas separadas, nariz simple trazada con líneas suaves + sombreado nasal lateral, pecas y rubor suave en personajes jóvenes, arrugas profundas y bolsas marcadas debajo de los ojos en mayores/amenazas.
- **Piel y pelo** (`FIJO`): piel con degradado aerografiado en frente/mejillas/barbilla (tono durazno/oliva/grisáceo en cadáveres o amenaza); pelo en mechones vectoriales con líneas finas de textura interior.
- **Contraste protagonista vs antagonista** (`FIJO`): protagonista de rasgos simétricos, limpios y ojos grandes empáticos; antagonistas con **sonrisa ancha rígida mostrando demasiados dientes**, ojeras violáceas/grisáceas, dientes desiguales/amarillentos, postura ligeramente encorvada o rígida mirando de frente.
- **Ropa** (`FIJO`): uniformes/atuendos reconocibles al instante (suéter tejido, uniforme policía/paramédico, ropa de época) con micro-detalles narrativos clave (etiqueta `COSTUME $24.99`, `WARD 9`, pantuflas en la nieve).

---

## 7. Expresiones y actuación
| Emoción | Ojos | Cejas | Boca | Postura | Cuándo aparece | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| Miedo / alarma | Muy abiertos, esclerótica visible arriba/abajo, pupila pequeña | Altas y juntas en el centro | Entreabierta tensa o línea fina | Frontal rígida, manos cerca del pecho/teléfono | Revelaciones, llamadas, sierra cortando puerta | **FIJO** |
| Llanto contenido | Muy abiertos/brillantes + lágrimas largas translúcidas en gotas verticales | Inclinadas hacia arriba al centro | Tensa o temblando | Mirada fija a cámara | Peligro prolongado (V1 casi todo el video; V2 al final) | **FIJO** |
| Sonrisa inquietante (antagonista) | Fijos, sin parpadeo, párpados pesados o desorbitados | Rectas o ligeramente fruncidas | Sonrisa demasiado ancha con dientes expuestos | Frontal inmóvil o acercamiento leve | Autoridad falsa, paramédico, dentista/saqueadores | **FIJO** |
| Alivio breve / parpadeo | Párpados cerrados (`blink`) 1 beat | Relajadas | Ligeramente hacia arriba | Exhalación / hombros bajan | Cuando cree que está a salvo (antes del giro) | **FIJO** |
| Horror extremo / choque | Ojos completamente dilatados o pupilas pequeñas sobre sombra negra | Arqueadas al máximo | Boca abierta en `O` o grito | Inclinación / blackout parcial | Clímax, espejo en V3, oscuridad con lámpara en V2 | **FIJO** |

*(Duración de cada cambio de expresión: `0.2–0.5 s` en cortes de boca/ojos tipo rigging swap, sostenidos `1–3 s` por plano.)*

---

## 8. Arquitectura y escenarios
- **Tipo de lugares** (`FIJO`): espacios cerrados y claustrofóbicos (interior de patrulla con reja, cabaña de madera nevada, pasillo verde de hospital, salón victoriano con velas, tienda/botica oscura, museo).
- **Profundidad y capas** (`FIJO`): composición en **3 capas claras** (primer plano: reja/marco de puerta/velas/celular; plano medio: personaje centrado; fondo desenfocado o plano con detalle narrativo: carretera nocturna, árboles nevados, estantes de frascos, vitrina).
- **Objetos repetidos narrativos** (`FIJO`): puertas con múltiples cerrojos, teléfonos/pantallas 911 con onda de audio verde, mapas estilo radar oscuro, notas manuscritas/listas, retrovisores, etiquetas/brazaletes con texto legible.
- **Clima / hora** (`FIJO`): casi siempre **noche** (`2:14 AM`, `2:21 AM`, luna llena, nieve cayendo, luces de faros/sirenas). Solo flashbacks/museo/salón con luz interior artificial.

---

## 9. Zoom y movimiento, plano por plano (desde `_planos`)
Comparando el primer y último fotograma de cada plano muestreado:

| Patrón | Evidencia exacta en `_planos` | Intensidad / velocidad | Estado |
| --- | --- | --- | --- |
| **Zoom-in lento continuo (push-in)** | V1 `planos01`: retrovisor ojos del policía (`+15–20%`), reacción Ava (`+5–10%`); V1 `planos02`: etiqueta `$9.99` (`+20%`), teléfono (`+10%`), mapa (`+15%`); V2 `planos01`: paramédico cara (`+10%`), Ava al teléfono (`+15–20%`), pantuflas (`+10%`); V3 `planos01`: dama del gancho (`+20–30%`), dentista (`+10–15%`) | `~5–20%` (hasta `~30%` en ganchos) a velocidad suave y constante durante `1.5–3.5 s` | **FIJO** |
| **Swap de pose/boca/accesorio sobre plano quieto** | V1 `planos01`: Ava parpadea y mueve ojos a la ventana; V2 `planos01`: sierra/brazo en puerta; V3 `planos01–02`: saqueador acerca alicates, dentista hierve dientes, dama abre sonrisa | Cambio discreto de partes (ojos, cejas, boca, mano, prop) + ligero *scale* o *bob* | **FIJO** |
| **Desplazamiento lateral / parallax leve** | V2 `planos01`: pasillo verde y exterior cabaña; V3 `planos01`: soldados marchando / barcos navegando; V1 `planos03`: policía y pantalla desenfocada | Movimiento horizontal suave de capas (`5–15%` de encuadre) | **VARIABLE** |
| **Efectos de golpe/transición** | V1 `planos02–03`: números rojos `3-2-1` sobre el centro, desenfoque horizontal al girar el coche; V2 `planos02`: silueta oscura del paramédico con ojos/dientes iluminados; V3 `planos01–02`: fade a casi negro antes de corte y reflejo azulado del fantasma en el espejo | Rápido (`0.2–0.6 s`), sincronizado con golpe de audio o giro | **FIJO** |
| **Scroll vertical de listas/documentos** | V1 `planos03`: lista `NEXT CITY` (12 nombres) sube lentamente; V1 `planos02`: lista `Grace… AVA` hace paneo/highlight | Scroll vertical continuo + círculo/tachado rojo animado | **VARIABLE** (cuando hay pista escrita) |

---

## 10. Texto en pantalla, subtítulos y overlays HUD
| Elemento | Especificación observada | Estado |
| --- | --- | --- |
| **Subtítulos principales** | Sans-serif geométrica **muy bold** en **MAYÚSCULAS** (estilo Montserrat/Inter ExtraBold/Black), centro-inferior (~`78–85%` de altura), borde/sombra negra limpia | **FIJO** |
| **Bloques y resaltado** | `1–4` palabras por golpe visual; palabras base en **blanco** (`#FFFFFF`) y **palabra clave / énfasis** en **amarillo/dorado** (`#F5C542`–`#FFD54F`) o **rojo coral** (`#E5484D`–`#F1455C`) para peligro/sangre/giro (en V3 también **verde enfermizo** para *"ROTTED TOO"* y **tipografía ilustrada** para *"DEAD MEN'S TEETH"* / *"WATERLOO"*) | **FIJO** |
| **Reloj / badge superior** | Pill/rectángulo oscuro redondeado centrado arriba (`~8–12%` Y) con borde cálido/rojo fino y texto compacto: `911 CALL 0:06` → `REAL POLICE 3:58` (V1), `2:14 AM` → `HELP 3:25` → `HELP IS HERE 0:00` (V2). No aparece en V3 | **VARIABLE** (`FIJO` en interactivos) |
| **Burbujas de comentarios reales** | Capturas blancas tipo comentario TikTok (avatar + usuario + texto) apareciendo sobre el personaje/escena en los primeros segundos y momentos de giro (V1 y V2) | **VARIABLE** (`FIJO` en series por episodios) |
| **Opciones interactivas A/B** | Dos botones/pills apilados (o lado a lado) al final: fondo oscuro translúcido, borde/etiqueta dorada o blanca (`A OPEN IT` / `B CALL 911` en V1; `SAY "AVA"` / `LIE` en V2). También tachados rojos `X` para descartar opciones (`DANGER`, `HANG UP`, `COSTUME`) | **VARIABLE** (`FIJO` en interactivos) |
| **Títulos/contadores grandes** | Números `3`, `2`, `1` gigantes rojos con contorno negro sobre la cara; años grandes `1816 → 1857 → 1865` en caja dorada (V3) | **FIJO** |

---

## 11. Audio (datos objetivos + pendientes)
| Métrica | V1 | V2 | V3 | Estado |
| --- | --- | --- | --- | --- |
| Volumen medio / pico | `-21.9` / `-5.2 dBFS` | `-17.8` / `-4.6 dBFS` | `-13.6` / `-0.7 dBFS` | **VARIABLE** (V3 más fuerte por música protagonista) |
| Rango dinámico | `16.7 dB` | `13.1 dB` | `12.9 dB` | **FIJO** (alto en V1 por sustos) |
| Silencios absolutos (`>= 0.40 s`) | `0` | `0` | `0` | **FIJO** (siempre hay cama de ambiente/música continua) |
| Caídas de energía → picos bruscos | `152.0–153.5 s` → `153.75 s (+15.1 dB)`; `34.75–35.5 s` → `35.5 s (+12.4 dB)` | `53.0–53.75 s`, `98.25–99.0 s`, `200.5–201.25 s` (sin saltos `>= +10 dB`) | `14.5–15.25 s` → `15.5 s (+11.2 dB)` | **FIJO** (bajón de tensión breve antes del golpe) |
| **Género/BPM de música, timbre/acento de voz y SFX exactos** | *No verificable solo desde fotogramas/RMS* | *Idem* | *Idem* | **DUDOSO — confirmar con el usuario** |

---

## 12. Cómo está hecho (hipótesis basada en señales)
**Técnica probable:** **Animación 2D *cut-out* / *rigging* vectorial programática** (por ejemplo, After Effects / Rive / Spine / Remotion + SVG/ilustraciones 2D por capas), **NO video IA cuadro a cuadro ni 3D**.

**Señales concretas:**
- Los mismos personajes/assets (Ava, ojos, cejas, lágrimas, celular, fondo de cabaña, coche) mantienen **trazos y proporciones 100% idénticos** entre planos y entre distintos videos (V1 y V2), incluso con reciclaje exacto del rig.
- Los movimientos son **push-in suaves + swaps discretos de boca/ojos/cejas/brazos** sobre fondos en capas estáticas.
- Los HUDs (`911 CALL`, `REAL POLICE 3:58`, `HELP 3:25`), mapas tipo radar, ondas de audio, botones `A/B`, tachados `X`, listas con scroll y subtítulos con palabra resaltada son **gráficos vectoriales/UI nítidos superpuestos**.
- *(Nota: algunos fondos/props detallados podrían venir de ilustración digital/IA estática recortada y luego integrada en la composición 2D — `DUDOSO`.)*
