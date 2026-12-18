# ARA 1422 · Rocket Equation Lab

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="logo">

**Laboratorio de delta-v y razón de masa para cálculos honestos de cohetes.**

![print](assets/print.png)

## Qué hace

Un laboratorio de Tsiolkovsky: delta-v desde Isp y razón de masa, fracciones de propelente y carga, propelente necesario para un delta-v objetivo, margen y veredicto — más la suma multietapa en el ejemplo de la CLI. La torre naranja cuenta la historia: la etapa demo lleva 85% de propelente y aun así no alcanza 9,4 km/s — por eso los cohetes reales usan etapas.

![chart](assets/grafico.svg)

## Demo (salida real)

```
$ ./bin/ara1422 demo
Rocket Equation Lab — demo stage
delta_v_m_s: 5953.41
mass_ratio: 6.6667
propellant_kg: 102000.0
propellant_fraction: 0.85
payload_fraction: 0.05
exhaust_velocity_m_s: 3138.13
propellant_for_target_kg: 113998.1
margin_m_s: -3446.59
verdict: short
```

## Cómo ejecutarlo

Solo biblioteca estándar, cero dependencias. El servidor escucha solo en `127.0.0.1:14220`.

```sh
./bin/ara1422 demo                 # deterministic offline demo
./bin/ara1422 lab exemplo/rocket.json
./bin/ara1422 serve                # http://127.0.0.1:14220  (EN/PT/ES selector)
make check                        # tests + chart diff + demo + example
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1422","porta":14220}`
- `GET /api/demo` → fixed demo input + result
- `POST /api/lab` → JSON body with the input fields, JSON result with a `verdict` code

## Pruebas

Las pruebas cubren las matemáticas centrales, la API HTTP y los tres idiomas (diccionarios EN/PT/ES con las mismas claves, READMEs enlazados).

## Privacidad

Local y privado: sin red externa, sin CDN, sin telemetría. Tus entradas nunca salen de esta máquina.

## Límites honestos

Tsiolkovsky ideal: sin pérdidas de gravedad, arrastre o dirección. El ascenso real a órbita pierde ~1,5–2 km/s en eso.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
