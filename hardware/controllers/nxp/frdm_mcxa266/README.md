<!-- Generated from definition.yml; SHA-256: 4fcbaabb6faacbe6222bd7372031445d4803bcd803d599e368710748f666b1d6. Do not edit manually. -->
# NXP FRDM-MCXA266

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxa266 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXA266, frdm_mcxa266 |
| Named pin records | 7 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |
| application_flash | documented | value: 1; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |
| application_ram | documented | value: 256; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |
| primary_core_clock | documented | value: 240; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |

## Processors

### target

**Model:** MCXA266VLQ

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |
| can_fd | can_controller | Not specified |  | [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SW2 | Not specified | P1_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |
| SW3 | Not specified | P0_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |
| LED_RED | Not specified | P3_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |
| LED_GREEN | Not specified | P3_19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |
| LED_BLUE | Not specified | P3_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |
| UART_RX | Not specified | P2_3 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | P2_2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXA266 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266#features)
- manual: [UM12439 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12439&isHTMLorPDF=HTML)
- datasheet: [MCXAP144M240F61 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXAP144M240F61/page/topics/front_page_A27.html)
- part: [Processor product information](https://www.nxp.com/part/MCXA266VLQ)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa266/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
