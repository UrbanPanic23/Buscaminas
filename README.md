# Buscaminas Pixel Art

Buscaminas clasico con estilo pixel art tipo juego indie retro.

## Requisitos

- Python 3.8+
- Pillow (`pip install Pillow`)

## Como ejecutar

```bash
python main.py
```

## Como regenerar assets

```bash
python generate_assets.py
```

## Controles

- Clic izquierdo: destapar casilla
- Clic derecho: poner/quitar bandera
- Temporizador regresivo segun la dificultad

## Dificultades

| Nivel | Tablero | Minas | Tiempo |
|-------|---------|-------|--------|
| Principiante | 9x9 | 10 | 120s |
| Intermedio | 16x16 | 40 | 300s |
| Experto | 30x16 | 99 | 600s |

## Reglas

- 25% de las casillas contienen minas
- Destapar una mina = perder
- Tiempo a cero = perder
- Destapar todas las casillas seguras = ganar
- Las casillas vacias destapan automaticamente sus vecinas
- Primer clic siempre seguro (minas se generan despues)

## Assets visuales

```
assets/
├── covered.png          # casilla cerrada (64x64)
├── discovered.png       # casilla abierta (64x64)
├── mine.png             # bomba (64x64)
├── flag.png             # bandera (64x64)
├── spritesheet.png      # hoja de sprites completa
├── numbers/             # numeros 1-8 (64x64 c/u)
│   ├── 1.png
│   ├── 2.png
│   └── ...
├── victory/
│   └── banner.png       # pantalla de victoria
├── defeat/
│   └── banner.png       # pantalla de derrota
└── buttons/
    ├── iniciar.png      # boton iniciar
    ├── reiniciar.png    # boton reiniciar
    └── salir.png        # boton salir
```

## Personalizacion

Editar `generate_assets.py` para cambiar colores, diseno de sprites o resolucion.
Re-ejecutar `python generate_assets.py` para regenerar todos los PNGs.

## Estructura del proyecto

```
buscaminas/
├── main.py                ← interfaz grafica con assets visuales
├── game_logic.py          ← logica del juego
├── generate_assets.py     ← generador de sprites pixel art
├── assets/                ← sprites generados
└── README.md
```
