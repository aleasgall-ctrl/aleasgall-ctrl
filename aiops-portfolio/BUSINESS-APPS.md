# Мої інженерні розробки — AutoOrder & Radio Player

Мої розробки та інженерні рішення для автоматизації бізнес-процесів: інтеграція автозамовлення та керованого аудіовідтворення. This portfolio presents my engineering development and integration work, the documented application capabilities, and independent interactive examples on synthetic data rather than production code.

## AutoOrder — replenishment recommendation system

**Problem:** support replenishment decisions using sales and stock information while separating calculation from business-system writes.

**Documented project capabilities:** sales and stock data ingestion; calendar/event-aware demand recommendations; Python/FastAPI application with PostgreSQL; read-only source integration with the ERP.

**Моя розробка / My engineering development:** infrastructure design and setup, secure web access and TLS, domain-based authentication integration, deployment/operations workflows, and review of technical and business-logic assumptions.

### Conceptual architecture

```mermaid
flowchart LR
    S["Sales / stock (read-only)"] --> I["Data integration"]
    C["Calendar / events"] --> I
    I --> R["Recommendation service"]
    R --> D["Application database"]
    R --> U["Operator review"]
```

The offline demo illustrates a simplified, independently devised recommendation using synthetic demand, stock and an optional reserve. Its editable inputs and result demonstrate the concept only; no actual ERP connection or order submission exists.

## Radio Player — centrally managed edge audio

**Problem:** keep distributed audio endpoints usable during loss of connectivity while coordinating playback and reporting.

**Documented project capabilities:** a Python/FastAPI backend and PostgreSQL; Linux/Raspberry Pi player using mpv; centrally scheduled playback, local media cache, periodic status reporting, prioritized announcements, timed pauses and recovery; operational monitoring integration.

**Моя розробка / My engineering development:** audio playback recovery and configuration, timed pause workflow, player operations and backup procedures.

### Conceptual architecture

```mermaid
flowchart LR
    A["Operator"] --> S["Scheduling / media service"]
    S --> C["Edge cache"]
    C --> P["Local playback"]
    P --> T["Status and playback telemetry"]
    T --> S
    E["Authorized priority event"] --> P
```

The offline demo simulates link loss and recovery, continued cached playback, and user-triggered priority modes. Optionally, a visitor can select their own local audio file for playback in the browser. No media, safety-alert audio, real schedules, endpoint details or operational control messages are bundled. It is not an emergency notification system.

## Try the examples

Download [business-apps.html](business-apps.html) from GitHub and open it in a browser. The file uses local browser state only and makes no server requests. The recommendations and radio states are based entirely on synthetic data.

**Code access:** actual application repositories remain private. This showcase contains no internal business data, production source, credentials, real media, configuration, topology, endpoint identifiers or deployment instructions.
