# Zodmi

A multilingual daily horoscope app for individuals and pairs. A free line opens a story. One voluntary rewarded ad opens the corresponding reading for the day. Each unlocked card can be shared as a portrait image.

**Repository status** · Production implementation is pending. This repository contains the product specification, engineering handoff, acceptance scenarios and a written UX reference. The earlier offline prototype used the working name **Səma**. **Zodmi** is the working production name.

## Start here

1. Read [AGENTS.md](AGENTS.md), the [product specification](docs/PRODUCT.md) and [technology decisions](docs/DECISIONS.md).
2. Follow the [agent method](docs/AGENT-METHOD.md), [delivery plan](docs/DELIVERY.md) and [current status](docs/STATUS.md).
3. Follow the [system and API contract](docs/SYSTEM.md), [content and locale rules](docs/CONTENT.md) and [notification and operations plan](docs/OPERATIONS.md).
4. Check the [acceptance matrix](docs/ACCEPTANCE.md) and [response examples](fixtures/readings.json) before changing an interface.

## Verify the handoff

Run from the repository root with Python 3:

```sh
python3 tools/check_handoff.py
```

The checker verifies document links, locked/unlocked response field boundaries, examples, acceptance IDs and the proposed 32-locale roster. The public repository contains [screen and interaction guidance](reference/README.md). The offline prototype and its embedded artwork are separate owner-held artifacts. M1 can start from this specification without those files. Application CI and device tests belong to the implementation milestones.

## Codex üçün başlanğıc

[İcra tapşırığını aç](docs/CODEX-START.md). İcra M0 uyğunluq yoxlamaları ilə başlayır, sonra M1 işlək axınına və növbəti mərhələlərə keçir. Real reklam hesabları, mağaza imzalama açarları və istehsal məlumatları tələb olunmadan yerli işə başlamaq mümkündür.

The decisions are implementation defaults verified against source documentation where applicable. Native device/provider feasibility, editorial review, final visual acceptance and measured cost remain pending evidence.
