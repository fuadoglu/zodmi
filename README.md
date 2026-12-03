# Zodmi

A multilingual daily horoscope app for individuals and pairs. A free line opens a story. One voluntary rewarded ad opens the corresponding reading for the day. Each unlocked card can be shared as a portrait image.

**Repository status** · Production implementation is pending. This repository contains the product specification, engineering handoff, acceptance scenarios and an offline UX reference. The historical **Səma** name appears inside that reference. **Zodmi** is the working production name.

## Start here

1. Read [AGENTS.md](AGENTS.md) and the [product specification](docs/PRODUCT.md).
2. Use the [delivery plan](docs/DELIVERY.md) for the first implementation slice, dependencies and release gates.
3. Follow the [system and API contract](docs/SYSTEM.md), [content and locale rules](docs/CONTENT.md) and [notification and operations plan](docs/OPERATIONS.md).
4. Check the [acceptance matrix](docs/ACCEPTANCE.md) and [response examples](fixtures/readings.json) before changing an interface.

## Run the reference

With Node.js 22 or later and Python 3, run from the repository root:

```sh
node reference/build.mjs
python3 -m http.server 8080 --bind 127.0.0.1 --directory reference
```

Open http://127.0.0.1:8080/. The reference uses browser-local data, simulated rewards and three languages. No provider credentials are needed. See [reference notes](reference/README.md).

```sh
python3 tools/check_handoff.py
```

This verifies handoff links, sample response boundaries, acceptance IDs and reference build inputs. Application CI and device tests belong to the implementation milestones.

## Codex üçün başlanğıc

[İcra tapşırığını aç](docs/CODEX-START.md). İlk nəticə üçün M1 mərhələsi nəzərdə tutulub. Real reklam hesabları, mağaza imzalama açarları və istehsal məlumatları tələb olunmadan yerli işə başlamaq mümkündür.
