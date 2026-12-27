# El papel en cifra del conde de Nieva (1536): registro de trabajo

Biblioteca Nacional de España, Mss/1757, f. 36. La lectura está en `lectura_carta_nieva_1536.md`; la clave y el sistema, en `README.es.md`.

## Idea general

Dieciséis renglones, 773 signos de 21 formas, con las palabras separadas. Es una sustitución simple. La clave sale de las palabras cortas que se repiten («que», «de», «por», «el»).

## Pruebas

### Prueba 1 · La clave cerrada en los renglones apartados (2026-12-26)

- **Scripts:** `analisis/tabla_1536.py`, `analisis/prueba_reserva.py`
- **Semilla:** 20360001
- **Orden:** `python3 -I analisis/prueba_reserva.py .`
- **Resultados:** `resultados/prueba1_reserva.json`
- **Predicción sellada:** `resultados/prediccion_1.md`, guardada en el historial antes de copiar los renglones 12 a 16

**Antes de mirar.** Menos del 2 % de signos sin valor; naturalidad por encima de -1,30 y mejor que 1.000 tablas barajadas; al menos el 60 % de las letras en palabras del *Quijote* de cuatro letras o más.

**Resultado.** Signos sin valor, 0 de 208. Naturalidad, -1,006; la mejor barajada, -1,561. Letras en palabras, 55,3 %: **no llega al 60 % previsto**; la mejor barajada, 13,9 %. Los trozos del *Quijote* van de 43,8 a 84,6 %. La clave lee la parte reservada, con una previsión fallada de tres.

**Límite.** Quien copió la parte reservada conocía ya la clave.

## Decisiones

- La «e» se lee q delante de «2» y s en los demás sitios. La regla estaba en la tabla cerrada.
- La minuta del f. 40r se miró en el visor después de la prueba. Es otra carta: habla de la estancia en Nápoles, del ejército y del ataque francés a Saboya, y dice que el duque de Alba «entra continuamente en consejo». No es la solución de este papel.
- El inventario une el papel a la carta de Arnedo. Se propone separarlos, por lo que dicen los dos textos.

- **Revisión de 13 palabras (2026-12-27), pedida por Cyphersolver.** Todas tienen los signos claros: son errores del papel, no lecturas nuestras equivocadas. Cuatro son letras en claro escritas en lugar de su signo («a», «c», «o»; inferido). Detalle en `resultados/revision_13_palabras.md` y figura en `docs/img/revision_13_palabras.jpg`.

## Pendiente

- Revisión por una persona experta.
- «Ginba»: mirado con aumento el 2026-12-27; los seis signos se ven y no falta ninguno.
