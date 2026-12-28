# Business applications — public case studies

These de-identified case studies describe documented capabilities of deployed-team projects, together with my infrastructure, integration, deployment and operational work. They do not establish sole authorship of the full applications. The interactive examples are new, standalone portfolio implementations rather than excerpts of production software.

## AutoOrder — replenishment recommendation system

**Problem:** support replenishment decisions using sales and stock information while separating calculation from business-system writes.

**Documented project capabilities:** sales and stock data ingestion; calendar/event-aware demand recommendations; Python/FastAPI application with PostgreSQL; read-only source integration with the ERP.

**My contribution:** infrastructure setup, secure web access and TLS, domain-based authentication integration, deployment/operations support, and review of technical and business-logic assumptions. This case does not claim authorship of the entire recommendation algorithm or verified accuracy of forecasts.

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

**My contribution:** recovery of audio playback, configuration and operational support of the player, timed pause behavior and backup procedures. This describes a team application and my operational work, not a claim to sole authorship of its entire source code.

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
