# ampio-config
My Ampio Configuration

The complete served configuration, including Panel Salon, requires
**hacs-ampio 0.12.0 / aioampio 2.7.0** or newer. Install the integration
update, fully restart Home Assistant, then use **Ampio -> Reconfigure**.

## Panel Gabinet

The served [ampio.yaml](ampio.yaml) includes the M-DOT-4 at CAN ID `0x1F3E`
(model 8, area `Gabinet`):

- Four existing touch inputs, preserving IDs `button1` through `button4`.
- Eight independent RGB lights: `symbol1` through `symbol4` for engraved
  symbols and `status1` through `status4` for status indicators.
- One module-wide `buzzer` exposed as a Home Assistant siren.

Panel outputs require **hacs-ampio 0.11.0** and **aioampio 2.6.0** or newer.
Install the integration update and restart Home Assistant fully, then use
Ampio **Reconfigure** to download the updated YAML from:

<https://raw.githubusercontent.com/kstaniek/ampio-config/refs/heads/main/ampio.yaml>

The new default entity IDs are
`light.gabinet_podswietlenie_przycisku_1` through
`light.gabinet_podswietlenie_przycisku_4`,
`light.gabinet_status_przycisku_1` through
`light.gabinet_status_przycisku_4`, and `siren.gabinet_buzzer`.
HA preserves registry customizations and may add suffixes for existing names.

Per-field brightness scales RGB channels. Keep both global symbol/status
brightness gains at 100% in panel logic for the full range. Native conditions
can override runtime output commands. RGB/brightness and buzzer playback use
assumed state; binary status power also follows panel feedback.

Updating this repository does not automatically reload a downloaded HA
configuration. Reconfigure is required after the runtime update and restart.

## Panel Salon

The configuration includes M-DOT-15 / M-DOT-15LCD at CAN ID `0x21E1`,
model 27, area `Salon`: touch input `button10` on `binout.10`, independent
`symbol10` and `status10` RGB lights on field 10, and one module-wide buzzer.
The 800 ms long-press and 400 ms double-press thresholds match Panel Gabinet.

This entry requires **hacs-ampio 0.12.0 / aioampio 2.7.0**. Install
those versions before importing this configuration into Home Assistant. Fully
restart HA after updating HACS, then use **Ampio -> Reconfigure** to fetch
this file. Older libraries reject model 27 and fail the whole import.

Ampio's [device catalog](https://github.com/ampio-com/node-red-contrib-ampio/blob/master/ampioin/db/devtypes.json)
identifies model 27 as M-DOT-15LCD. The
[M-DOT-15 manual](https://help.ampio.com/en/modules/m-dot-15/) documents fifteen
touch fields, RGB symbol backlights, status LEDs and a buzzer. Fields 1-15
can be configured with the same schema; this file enables only field 10.
Library and HA tests use synthetic frames and mocked physical I/O for this
model. Physical input, LED and buzzer acceptance on Panel Salon remains
pending. LCD display control is outside this configuration.

For Panel Salon at `0x21E1`, the reported hardware is PCB 2 with firmware
10032. Touch events work after a full HA restart, but the user reports no
response to backlight, status-light or buzzer commands with aioampio 2.7.0.
The cause is not yet established. Treat output compatibility for this
revision as unresolved, even when YAML validation passes.

## Other supported touch panels

hacs-ampio 0.12.0 / aioampio 2.7.0 also support these
models with touch events, independent RGB symbol/status lights and one buzzer:

| Panel | YAML model | Valid fields |
| --- | --- | --- |
| M-DOT-2 | 33 | 1-2 |
| M-DOT-6 | 32 | 1-6 |
| M-DOT-9 | 11 | 1-9 |

Use `states: [binout.N]` for touch field N and `field: N` for each RGB light.
The library rejects channels outside the model's field count. Use the actual
module CAN ID when adding an entry; this file does not configure these three
additional panel models. Their protocol tests use synthetic frames, and
physical acceptance remains pending.

## Validation

CI checks YAML syntax and initializes the configuration with aioampio 2.7.0,
matching hacs-ampio 0.12.0. Initialization validates models and resources
without connecting to a CAN gateway. To run the same checks with Python 3.12
or newer:

```sh
python -m pip install aioampio==2.7.0 yamllint
yamllint ampio.yaml
python scripts/validate_config.py
```
