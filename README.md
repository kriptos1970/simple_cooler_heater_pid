![Logo](assets/logo.png)
# Simple Cooler Heater PID Controller

**A focused fork of [Simple PID Controller](https://github.com/bvweerd/simple_pid_controller) that adds cooling mode and direct output control.**

> This README only describes what this fork changes and how to install it. The
> upstream project remains the reference for PID tuning, terminology, the
> standard entities and the general behaviour:
> [bvweerd/simple_pid_controller](https://github.com/bvweerd/simple_pid_controller#readme).

> **Vibe coding (fork changes).** The cooling-mode support, the output entity,
> the Italian translation, the documentation and the repository automation
> added in this fork were developed through an AI-assisted, conversational
> workflow. The upstream integration predates this work.

[Italiano](README.it.md)

## What this fork adds

### Cooling mode

A **Cooling Mode** switch (`cooling_mode`) is added to every controller. It is
enabled by default for new installations.

- **Cooling Mode on:** the three PID gains are negated before the calculation,
  so the output rises when the measured temperature rises. This is the
  behaviour needed by a fan, a Peltier cooler or another cooling actuator.
- **Cooling Mode off:** the original heating behaviour is used.
- Existing configurations keep working; the switch state is restored after a
  restart.

### Optional output entity

The config flow and the options now accept an optional **Output Entity**.

When it is set, every PID update writes the calculated output directly to the
selected entity:

| Target domain | Service used | Notes |
|---|---|---|
| `number`, `input_number` | `set_value` | Rounded when the target's step is 1 or more |
| `fan` | `set_percentage` | Clamped to 0–100 |
| `light` | `turn_on` with `brightness_pct` | Clamped to 0–100 |

Leave the field empty to keep the upstream behaviour: the integration only
publishes the `PID Output` sensor and an external automation decides what to do
with it. Unsupported domains are skipped and logged as a warning.

### Italian UI

`translations/it.json` adds Italian labels for the config flow and several
entities.

## Requirements

- Home Assistant with custom integration support.
- A numeric `sensor` as the process variable.
- `simple-pid==2.0.1`, installed automatically by Home Assistant.
- Only one PID controller should drive a given output entity.

## Install

### HACS (recommended)

1. Open **HACS → Integrations**.
2. Open the **⋮** menu → **Custom repositories**.
3. Add `https://github.com/kriptos1970/simple_cooler_heater_pid` and choose
   **Integration**.
4. Search for **Simple cooler heater PID Controller**, install it and restart
   Home Assistant.

### Manual

1. Copy `custom_components/simple_cooler_heater_pid` into
   `/config/custom_components/`.
2. Restart Home Assistant.

### Configure

1. Go to **Settings → Devices & Services → Add Integration** and choose
   **Simple cooler heater PID Controller**.
2. Enter a name, the input sensor, the input/output ranges and, if needed, the
   **Output Entity**.
3. Open the controller, set the PID parameters and use the **Cooling Mode**
   switch to choose cooling or heating.

### Remove

Delete the integration from **Settings → Devices & Services**. For a manual
installation, remove the `custom_components/simple_cooler_heater_pid` folder
and restart Home Assistant.

## Support

Use the [issue tracker](https://github.com/kriptos1970/simple_cooler_heater_pid/issues)
for this fork. For the standard PID behaviour and its documentation, refer to
the upstream project.

## Provenance and credits

This fork is based on
[bvweerd/simple_pid_controller](https://github.com/bvweerd/simple_pid_controller)
(Apache-2.0) and uses [simple-pid](https://pypi.org/project/simple-pid/). The
fork-specific work was developed through AI-assisted, conversational iteration:
the maintainer defined the requirements and reviewed the result; the AI
assistant produced the code changes, tests and documentation. The upstream
project predates this work.

## License

[Apache License 2.0](LICENSE). This repository is a fork of an Apache-2.0
project and keeps that license; the MIT license used by other projects in this
account does not apply here. See [NOTICE](NOTICE) for the upstream attribution
and the summary of changes.
