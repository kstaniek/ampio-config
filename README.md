# ampio-config
My Ampio Configuration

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
