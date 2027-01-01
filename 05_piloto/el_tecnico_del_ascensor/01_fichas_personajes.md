# Fichas de Personajes — *El técnico del ascensor*

> **Ficción original** · Estilo: `estilo-terror-cutout-interactivo` (Remotion 2D SVG cut-out · `1080x1920` · `30 fps` · sin generador de imágenes).

## 1. Protagonista — **Clara** (24 años · tú en 2.ª persona)
- **FICHA fija (53 palabras):**
  Mujer joven de veinticuatro años, rostro ovalado de tono cálido claro (`#E7C5B0`) con rubor tenue y pecas discretas sobre la nariz. Ojos grandes avellana-ámbar (`#7B5B3A`) con iris brillante, cejas oscuras muy expresivas, cabello castaño oscuro (`#2B211E`) en capas hasta los hombros. Suéter tejido verde-teal (`#356867`), bolso cruzado azul marino (`#1A3847`) y reloj plateado.
- **Rig SVG Remotion:**
  - Contorno exterior: `stroke="#161114" strokeWidth={2}`
  - Swaps de expresión: `alarma`, `llanto` (lágrimas translúcidas verticales), `alivio`, `horror`, `blink`
  - Props integrados: celular con linterna fría (`#D3C6B8`), llave oxidada con etiqueta `SÓTANO -2`
- **Voz Fish Audio:** `mujer_nueva` — `395db581682b4fd693c03d1c6544e7a0` (usar preset `whisper` cuando susurra dentro de la cabina).

## 2. Antagonista — **El "Técnico"** (45 años · identidad desconocida)
- **FICHA fija (55 palabras):**
  Hombre de cuarenta y cinco años, rostro angular pálido y frío (`#B8A8A0`) con ojeras violáceas marcadas (`#5C5E70`). Cabello gris oscuro peinado hacia atrás (`#26323B`), cejas gruesas rectas, ojos fijos sin parpadeo y sonrisa ancha rígida con dientes desiguales (`#D3C6B8`). Overol azul pizarra (`#2A3756`), credencial plastificada sin foto y **botas negras completamente nuevas sin grasa** (`#161114`).
- **Detalles delatores (plantados en cámara):**
  1. Credencial colgada en blanco (sin foto ni nombre de empresa).
  2. Botas nuevas de goma limpia, con borde de etiqueta blanca en la suela.
  3. Llave metálica vieja atada con cinta roja: **`SÓTANO -2`**.
- **Rig SVG Remotion:**
  - Apariciones por capas: silueta en la rendija del techo, primer plano de botas, rostro parcial en sombra con sonrisa rígida y push-in lento (`+20%`).
- **Voz Fish Audio:** `autoridad` — `7c76e349434d4f1e97078d924acea65f` (tono calmado y educado que contrasta con el peligro).

## 3. Voz secundaria / Rescate — **Bombero** (por intercom / hueco)
- **FICHA fija (40 palabras):**
  Figura en silueta detrás de las puertas metálicas del ascensor (`#0F1219`), casco oscuro con franja reflectante ámbar tenue (`#CF8F69`), guantes gruesos negros y haz estrecho de linterna fría (`#928BA6`). Nunca muestra el rostro completo para mantener la duda en el cierre.
- **Voz Fish Audio:** `juan` — `c57eec37a2474079a103bc9200afd74d` (con filtro pasa-banda tipo radio/intercom en FFmpeg).

## 4. Narrador y susurro del hueco
- **Narrador principal (2.ª persona):** `relator_terror` — `43e1948b1a544700bd88250916cd31e8`
- **Susurro detrás de la pared / giro:** `susurro_masculino` — `8a92f5fc53f9442e94611561a03ffdf6`

## 5. Paleta HEX fijada del episodio
- **Base fría (hueco, noche, pantalla):** `#0F1219`, `#1F1921`, `#26323B`, `#414960`, `#54656E`, `#5C5E70`, `#928BA6`
- **Base cálida (cabina, luz de emergencia, piel):** `#4E3B39`, `#704B37`, `#946D53`, `#CF8F69`, `#DFC091`, `#E7C5B0`
- **Acentos:** teal suéter `#356867`, azul overol `#2A3756`, óxido/sangre etiqueta `#864A35`, alerta roja `#E5484D`, énfasis dorado `#F5C542`
