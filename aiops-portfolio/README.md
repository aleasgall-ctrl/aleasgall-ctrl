# Oles — AI Infrastructure & AIOps Portfolio

**Senior Systems Administrator · DevOps Engineer · Network Architect**

Розробляю та інтегрую AI-агентів, моніторинг, автоматизацію й кероване відновлення інфраструктури.  
I design and integrate AI-assisted infrastructure operations, observability, incident management and controlled recovery workflows.

> Публічна демонстраційна версія. **Усі приклади та пристрої вигадані.** Тут немає коду, конфігурацій, адрес, журналів, облікових даних, реєстрів або метрик реальної компанії. Закрита інфраструктура та репозиторії не підключені.

## Мої інженерні розробки / Selected engineering projects

| Проєкт | Що демонструє |
| --- | --- |
| **Hermes AI integration** | Адаптація open-source Hermes Agent (Nous Research): спеціалізовані інженерні skills, read-only інтеграції, оркестрація та контроль дозволів. Базовий агент не є моєю розробкою. |
| **Unified NOC** | Централізований read-only огляд стану інфраструктури, реєстр об'єктів, історія інцидентів та підтримка стану UNKNOWN. |
| **Incident Gateway** | Нормалізація сигналів, кореляція на рівні об'єкта, дедуплікація, життєвий цикл інциденту, черга повідомлень і стабільне відновлення. |
| **Infrastructure automation** | Інвентаризація, health checks, діагностичні runbooks, контрольоване відновлення та перевірка результату. |
| **[AutoOrder — replenishment recommendations](BUSINESS-APPS.md#autoorder--replenishment-recommendation-system)** | Рекомендації на основі продажів, залишків і календаря; FastAPI/PostgreSQL, read-only ERP. **Моя розробка:** інженерна інтеграція, інфраструктура, захищений доступ, розгортання та аудит. |
| **[Radio Player — centrally managed edge audio](BUSINESS-APPS.md#radio-player--centrally-managed-edge-audio)** | Центральна медіасітка, локальний кеш, Raspberry Pi, mpv, пріоритетні події й телеметрія. **Моя розробка:** налаштування автономного програвача, регламентні паузи, відновлення відтворення та резервування. |

## Як оцінити роботу / Try the portfolio

1. **[Інтерактивна DEMO у браузері](demo.html)** — натисніть *Download raw file* у GitHub та відкрийте файл у Chrome/Edge. Він працює без інтернету, токенів та інсталяції.
2. **[Архітектура та інженерні рішення](ARCHITECTURE.md)** — загальні схеми, межі AI-агента й правила обробки подій.
3. **[Демонстраційний Python-код](lab.py)** — незалежно написаний приклад кореляції інцидентів і approval-gated runbook.
4. **[Unit tests](test_lab.py)** та **[приклад реального виводу тестового запуску](example-output.txt)**.
5. **[AutoOrder + Radio Player — інтерактивна DEMO](business-apps.html)** — завантажити HTML і відкрити локально. Синтетичний розрахунок рекомендації; модель offline/online і пріоритетів аудіопрогравача, необов'язково власний локальний аудіофайл.
6. **[Business applications — описи й архітектурні схеми](BUSINESS-APPS.md)** і **[перевірки моделі](test_business_demo.js)** (`node test_business_demo.js`).

### Запуск Python-прикладу

Python 3.10+; виключно стандартна бібліотека. Немає зовнішніх залежностей чи мережевих дій.

```bash
git clone https://github.com/aleasgall-ctrl/aleasgall-ctrl.git
cd aleasgall-ctrl/aiops-portfolio
python lab.py
python -m unittest -v test_lab.py
```

### Приклад: три сигнали — один інцидент

```mermaid
flowchart LR
    A["Collector A"] --> N["Normalize"]
    B["Collector B"] --> N
    C["Collector C"] --> N
    N --> I["Incident per asset"]
    I --> Q["Deduplicated outbox"]
    Q --> M["One firing notification"]
    I --> H["NOC / history"]
```

Синтетичні collectors повідомляють про одну проблему: лабораторний об'єкт отримує один епізод і одне повідомлення FIRING. Повторні та застарілі події відкидаються; RECOVERED з'являється після підтвердження всіх відомих джерел і вікна стабільності. Втрата даних не означає UP.

### Приклад: контрольований AI/runbook flow

```mermaid
flowchart LR
    E["Incident"] --> D["Read-only diagnosis"]
    D --> P["Proposed action"]
    P --> G{"Operator approval?"}
    G -- No --> S["Stop / no changes"]
    G -- Yes --> R["Allowlisted action"]
    R --> V["Verify result"]
```

У лабораторії дія змінює лише об'єкт у пам'яті Python. Це приклад policy/runbook layer, не підключений LLM і не віддалене виконання.

## Technologies / domains

Python · Bash · PowerShell · Linux/systemd · FastAPI · SQLite · PostgreSQL · REST API · Zabbix · Prometheus · Grafana · Alertmanager · Graylog · Wazuh · Telegram · SNMP · SSH · WinRM · MCP · Raspberry Pi · mpv

## Verification and scope

Усі **9 тестів нового Python-прикладу пройшли**. Вони перевіряють кореляцію, ідемпотентність, recovery window, скасування recovery, stale events, UNKNOWN, нові епізоди та контроль дозволу.

У новій незалежній DEMO бізнес-застосунків пройдено 13 перевірок моделі рекомендацій та станів плеєра. HTML не використовує реальних даних, музики або підключень.

Це публічний educational showcase, створений для демонстрації принципів реалізації. HTML має сценарну симуляцію, Python — виконувану модель у пам'яті; вони не є production NOC, live AI agent або оригінальними компонентами закритої системи. Для production потрібні окремі механізми персистентності, авторизації, аудиту, моніторингу та інтеграційного тестування.
