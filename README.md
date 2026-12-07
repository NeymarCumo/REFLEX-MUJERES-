# Derechos de las mujeres en México (Reflex)

Sitio informativo hecho en **Python con Reflex**. Paleta morada, tipografía Roboto con escala de 8 tamaños, sin íconos, con animaciones al hacer scroll y datos verificados en fuentes oficiales.

## Cómo correrlo (Windows, PowerShell)

```powershell
cd mujeres
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m reflex run
```

Abre http://localhost:3000. La primera vez tarda unos minutos porque Reflex descarga sus dependencias del frontend.

Si PowerShell no te deja activar el entorno (`.venv\Scripts\activate`), ejecuta una vez:
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

En Mac/Linux: `source .venv/bin/activate` en lugar de `.venv\Scripts\activate`.

## Dónde editar

| Qué | Archivo |
|---|---|
| Textos, cifras, fuentes e **imágenes** | `mujeres/contenido.py` |
| Estructura de la página y estado (pestañas, filtros) | `mujeres/mujeres.py` |
| Colores, tamaños de letra, animaciones | `assets/styles.css` |
| Animación al hacer scroll y contadores | `assets/efectos.js` |

## Imágenes

Las imágenes van en `assets/img/`. Ahora hay ilustraciones provisionales (`.svg`). Para usar las tuyas:

1. Copia tus archivos a `assets/img/` (por ejemplo `portada.jpg`).
2. En `mujeres/contenido.py`, dentro de `IMAGENES`, cambia la ruta (`"/img/portada.jpg"`) y el texto alternativo (`alt`).

| Espacio | Dónde aparece | Tamaño recomendado |
|---|---|---|
| portada | Lado derecho de la portada | 1200 × 1400 (vertical) |
| derechos | Debajo de las pestañas de derechos | 1200 × 900 |
| historia | Franja panorámica de la línea del tiempo | 2000 × 900 |
| ayuda | Junto a los números de ayuda | 1200 × 900 |

Usa solo imágenes con permiso o licencia de uso.

## Antes de publicar

- Las cifras del SESNSP se actualizan cada mes; revisa el dato de feminicidio.
- La ENDIREH 2021 es la edición más reciente publicada por INEGI.
- Actualiza `FECHA_REVISION` en `contenido.py` cuando cambies datos.
- El pie aclara que no es un portal oficial del Gobierno de México; mantenlo si no lo es.
