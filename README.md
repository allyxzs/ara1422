# ARA 1422 · Rocket Equation Lab

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="logo">

**Delta-v and mass-ratio laboratory for honest rocket arithmetic.**

![print](assets/print.png)

## What it does

A Tsiolkovsky laboratory: delta-v from Isp and mass ratio, propellant and payload fractions, propellant needed for a target delta-v, margin and verdict — plus a multi-stage sum in the CLI example. The orange fuel-gauge tower fills with your propellant fraction story: this demo stage carries 85% propellant and still falls short of 9.4 km/s, which is exactly why real rockets stage.

![chart](assets/grafico.svg)

## Demo (real output)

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

## Run it

Standard library only, zero dependencies. The server binds to `127.0.0.1:14220` only.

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

## Tests

Tests cover the core math, the HTTP API and the three languages (EN/PT/ES dictionaries with identical keys, READMEs linked).

## Privacy

Local-first: no external network, no CDN, no telemetry. Your inputs never leave this machine.

## Honest limits

Tsiolkovsky ideal: no gravity, drag or steering losses. Real ascent to orbit loses roughly 1.5–2 km/s to those.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
