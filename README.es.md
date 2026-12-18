# ARA 1442 — Redshift Calculator

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="logo">

> Desliza una línea espectral hacia el rojo y lee el universo en expansión.

## Qué hace

Calcula el corrimiento z desde las longitudes de onda observada y en reposo, la velocidad de recesión relativista, la distancia comóvil y el tiempo de retrospectiva aproximados (cosmología plana solo con H0) y el factor de escala cósmico. Interfaz trilingüe EN/PT/ES con control de desplazamiento del espectro.

![print](assets/print.png)

Demo determinística (sin conexión, datos ficticios fijos, fecha de referencia 2026-12-18):

```text
redshift z: 0.5
recession velocity (km/s): 115304.8
distance (Mpc, approx.): 1736.51
lookback (Gyr, approx.): 4.656
{"redshift_z": 0.5, "velocity_km_s": 115304.8, "beta": 0.384615, "distance_mpc": 1736.51, "lookback_gyr": 4.656, "scale_factor": 0.666667}
```

Gráfico generado por el propio agente (comando `grafico`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
./bin/ara1442 demo
./bin/ara1442 calc exemplo/linha.json
./bin/ara1442 grafico assets/grafico.svg
./bin/ara1442 serve   # http://127.0.0.1:14420
```

Python 3.10+, solo biblioteca estándar, cero dependencias. `--lang en|pt|es` localiza las etiquetas de la CLI.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1442","porta":14420}`
- `GET /api/demo`
- `POST /api/calc` with JSON `{"observed_nm": 984.42, "rest_nm": 656.28, "h0": 70}`

## Pruebas

```sh
make check
```

Las pruebas unitarias cubren la física, la página trilingüe (mismas claves i18n en EN/PT/ES, selector, preferencia guardada) y los tres README enlazados.

## Privacidad

Local y privado: escucha solo en 127.0.0.1:14420, sin llamadas de red, sin telemetría, nada almacenado.

## Límites honestos

Límites honestos: distancia/retrospectiva usan una aproximación plana solo con H0 (sin integral de energía oscura); para distancias de investigación usa una calculadora cosmológica completa. La velocidad usa la fórmula Doppler relativista como apoyo intuitivo.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
