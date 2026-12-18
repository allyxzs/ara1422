# ARA 1422 · Rocket Equation Lab

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="logo">

**Laboratório de delta-v e razão de massa para contas honestas de foguete.**

![print](assets/print.png)

## O que faz

Um laboratório de Tsiolkovsky: delta-v a partir de Isp e razão de massa, frações de propelente e carga, propelente necessário para um delta-v alvo, margem e veredito — mais a soma multiestágio no exemplo da CLI. A torre laranja conta a história: o estágio demo carrega 85% de propelente e mesmo assim não alcança 9,4 km/s — é por isso que foguetes reais têm estágios.

![chart](assets/grafico.svg)

## Demo (saída real)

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

## Como rodar

Só biblioteca padrão, zero dependências. O servidor escuta só em `127.0.0.1:14220`.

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

## Testes

Os testes cobrem a matemática central, a API HTTP e os três idiomas (dicionários EN/PT/ES com as mesmas chaves, READMEs linkados).

## Privacidade

Local e privado: sem rede externa, sem CDN, sem telemetria. Suas entradas nunca saem desta máquina.

## Limites honestos

Tsiolkovsky ideal: sem perdas de gravidade, arrasto ou direção. A subida real à órbita perde ~1,5–2 km/s nisso.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
