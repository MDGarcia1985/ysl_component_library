<!-- Generated from definition.yml; SHA-256: 2ae664a8f4141d18fa6f163754a1c1fa665daaf89a6cf969f2ff1b5a83726041. Do not edit manually. -->
# NXP FRDM-MCXN236

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxn236 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXN236, frdm_mcxn236 |
| Named pin records | 65 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features) |
| application_flash | documented | value: 1; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features) |
| primary_core_clock | documented | value: 150; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features) |

## Processors

### target

**Model:** MCXN236VDF

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features) |
| can_fd | can_controller | Not specified |  | [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| J6 | micro_bus | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J5 | micro_bus | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

## Pin tables

### J1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1_1 | 1 | PIO3_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_2 | 2 | PIO4_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_3 | 3 | PIO2_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_4 | 4 | PIO4_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_5 | 5 | PIO2_8 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_6 | 6 | PIO2_0 |  |  |  | J1_3 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_7 | 7 | PIO3_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_8 | 8 | PIO3_12 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_9 | 9 | PIO3_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_10 | 10 | PIO0_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_11 | 11 | PIO3_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_12 | 12 | PIO2_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_13 | 13 | PIO1_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_14 | 14 | PIO3_17 |  |  |  | J1_11 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_15 | 15 | PIO2_9 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J1_16 | 16 | PIO0_22 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

### J2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J2_1 | 1 | PIO0_29 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_2 | 2 | PIO0_23 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_3 | 3 | PIO0_28 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_4 | 4 | PIO3_14 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_5 | 5 | PIO0_27 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_6 | 6 | PIO1_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_7 | 7 | PIO0_26 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_8 | 8 | PIO1_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_9 | 9 | PIO0_22 |  |  |  | J1_16 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_10 | 10 | PIO1_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_11 | 11 | PIO0_25 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_12 | 12 | PIO1_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_17 | 17 | PIO0_24 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_18 | 18 | PIO1_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J2_20 | 20 | PIO1_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

### J3

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J3_1 | 1 | PIO4_13 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_3 | 3 | PIO4_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_5 | 5 | PIO3_17 |  |  |  | J1_11 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_6 | 6 | RESET_B |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_7 | 7 | PIO3_16 |  |  |  | J1_1 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_9 | 9 | PIO3_15 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_11 | 11 | PIO3_14 |  |  |  | J2_4 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_13 | 13 | PIO2_7 |  |  |  | J1_12 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J3_15 | 15 | PIO3_12 |  |  |  | J1_8 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

### J4

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J4_2 | 2 | PIO4_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_3 | 3 | VSS17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_4 | 4 | PIO4_15 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_5 | 5 | PIO0_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_6 | 6 | PIO4_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_7 | 7 | PIO0_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_8 | 8 | PIO4_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_9 | 9 | PIO0_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_10 | 10 | PIO4_12 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_11 | 11 | PIO5_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J4_12 | 12 | PIO4_13 |  |  |  | J3_1 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

### J5

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J5_1 | 1 | PIO4_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J5_2 | 2 | PIO5_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J5_3 | 3 | PIO4_3 |  |  |  | J1_2 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J5_4 | 4 | PIO4_2 |  |  |  | J1_4 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J5_5 | 5 | PIO4_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J5_6 | 6 | PIO4_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

### J6

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J6_1 | 1 | PIO5_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J6_2 | 2 | PIO5_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J6_3 | 3 | PIO1_16 |  |  |  | J2_18 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J6_4 | 4 | PIO1_1 |  |  |  | J2_12 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J6_5 | 5 | PIO1_2 |  |  |  | J2_10 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| J6_6 | 6 | PIO1_0 |  |  |  | J2_8 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PIO1_8 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PIO1_9 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXN236 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236#features)
- manual: [UM12041 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12041&isHTMLorPDF=HTML)
- datasheet: [MCXN23x processor data sheet (PDF)](https://www.nxp.com/docs/en/data-sheet/MCXN23x.pdf)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn236/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
