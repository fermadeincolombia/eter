# ÉTER-21 — Adenda posterior al examen (auditoria21-e.md)

Fecha: 26 de diciembre de 2026. La escribió Code. Complementa `auditoria21-d.md` sin modificarla: esa acta está fijada por su SHA-256 en el
congelado `b2eaa588996f32df7435df169688d5b93e6ab0b16735b8ad4806aaeb575817e9`. Al escribir esta adenda no se había corrido el evaluador ni
leído etiquetas o puntajes.

## 1. Publicación del SHA-256 de los puntajes
- El commit `5c5d678` publicó el SHA-256 de `puntajes21.json` en `sha256_puntajes21_v0-15.txt`. `evaluar21.py` lo busca en
  `puntajes21-sha256.md`, que no existía: fue un error de nombre de Code.
- Con aprobación del Teatrero y autorización de Edwin, el commit `ffa26ce0587cb492816216f41849e31a064f5aaa` (26 dic 2026, 18:42:20 UTC)
  publicó `puntajes21-sha256.md` con el mismo SHA-256:
  `9236a695253fe66f386e8f3d56b53cac8a669be624af13fed04ee9a8c674a691`. No cambió `puntajes21.json` ni ningún programa.

## 2. Revisión de pr21v6, pr21v7 y pr21v8 (solo lectura, 18:33 UTC)
- **Examen:** ninguna de las 53 órdenes selladas nombra esas carpetas; las jaulas leyeron su vitrina, `venv18` y `/usr`.
- **Lo sellado:** `puntajes21.json` y `ordenes21-sha256.json` son archivos normales con el SHA-256 publicado. No hay enlaces simbólicos desde
  lab18, lab19, lab21, `eter` ni `venv18` hacia esas carpetas, ni archivos compartidos por enlace duro.
- **Evaluador:** los 21 programas congelados no las nombran. Los `.npz` de B, C y D están fuera de ellas y coinciden con el congelado.

**Dos limitaciones**
1. No se registró cada archivo que abrió el programa principal del examen fuera de las jaulas. Para esa parte la prueba es el código congelado, no
   un registro de aperturas.
2. La carpeta de etiquetas se indica al lanzar el evaluador. El código congelado no impide por sí mismo indicar otra; por
   eso se revisa la orden de lanzamiento.

## 3. Guiones de pr21v8 usados en los bancos B1 a B9
Se copiaron de `pr21v8_cgTE`, comprobando que la copia fuera idéntica, en las dos corridas del 25 de diciembre, antes de congelar y del examen.

| Guion | SHA-256 |
|---|---|
| `prueba_colision.py` | `e7f6fd78e0d6eabb11af090edc3bcce9044fe90ddb996ab2f8227075aed5325e` |
| `prueba_datos_jaula.py` | `f6aff003c129aac7bdd286fc5f37e844fb3abb8b6a25aa6050cac56375ebe40a` |
| `prueba_suplantadores.py` | `bdfeeb8bd020dacbc7c38b299025464c7053201436495d47cfd2229ba25ba042` |
| `prueba_verificar_manifiesto_A.py` | `53750b9116e9bb3b25448944ae4dddc2ccc75f1fbb09ec8b7bd18919e5db85eb` |
| `regresion_punto16_v4.py` | `137da687a1b7326fc99e5b980562064e0d71ea58ec594382d249531479e0cc97` |
