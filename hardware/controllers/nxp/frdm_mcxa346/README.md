<!-- Generated from definition.yml; SHA-256: 2371c8914fb4657faf8702105514ed41a70e887c45e5f0e7abebb515d281ed38. Do not edit manually. -->
# NXP FRDM-MCXA346

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxa346 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXA346, frdm_mcxa346 |
| Named pin records | 15 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |
| application_flash | documented | value: 1; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |
| application_ram | documented | value: 256; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |
| primary_core_clock | documented | value: 180; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |

## Processors

### target

**Model:** MCXA346VLQ

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |
| can_fd | can_controller | Not specified |  | [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| arduino_uart | uart | Not specified | RX: J1_2; TX: J1_4 | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| J1 | frdm_arduino | 16 | Not specified | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |

## Pin tables

### J1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1_2 | 2 | P2_3 |  |  | D0 |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_4 | 4 | P2_2 |  |  | D1 |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_5 | 5 | P3_17 |  |  |  |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_7 | 7 | P3_16 |  |  |  |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_9 | 9 | P3_15 |  |  |  |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_11 | 11 | P3_14 |  |  |  |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_13 | 13 | P3_13 |  |  |  |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |
| J1_15 | 15 | P3_12 |  |  |  |  | [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26) |

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SW2 | Not specified | P1_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| SW3 | Not specified | P0_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| LED_RED | Not specified | P3_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| LED_GREEN | Not specified | P3_19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| LED_BLUE | Not specified | P3_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| UART_RX | Not specified | P2_3 |  | uart |  | J1_2 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | P2_2 |  | uart |  | J1_4 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXA346 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346#features)
- manual: [UM12348 board manual (HTML)](https://docs.nxp.com/bundle/UM12348/page/topics/board_overview.html)
- datasheet: [MCXAP144M240F60 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXAP144M240F60/page/topics/front_page_A16.html)
- part: [Processor product information](https://www.nxp.com/part/MCXA346VLQ)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa346/common/pin_mux/pin_mux.c)
- pinout: [UM12348 Arduino header diagram](https://www.nxp.com/docs/en/user-manual/UM12348.pdf#page=26)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
