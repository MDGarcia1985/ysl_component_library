<!-- Generated from definition.yml; SHA-256: d3cfba23f4a7ca16f17b4435a53365409ee94e0f84d14742b3628314552f712f. Do not edit manually. -->
# NXP FRDM-MCXA156

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxa156 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXA156, frdm_mcxa156 |
| Named pin records | 65 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features) |
| application_flash | documented | value: 1; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features) |
| application_ram | documented | value: 128; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features) |

## Processors

### target

**Model:** MCXA156VLL

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features) |
| can_fd | can_controller | Not specified |  | [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| arduino_uart | uart | Not specified | RX: J1_2; TX: J1_4 | [UM12121 board manual (PDF)](https://www.nxp.com/docs/en/user-manual/UM12121.pdf) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| J6 | micro_bus | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J5 | micro_bus | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

## Pin tables

### J1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1_2 | 2 | P2_11 |  |  | D0 |  | [UM12121 board manual (PDF)](https://www.nxp.com/docs/en/user-manual/UM12121.pdf) |
| J1_3 | 3 | P1_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_4 | 4 | P2_10 |  |  | D1 |  | [UM12121 board manual (PDF)](https://www.nxp.com/docs/en/user-manual/UM12121.pdf) |
| J1_5 | 5 | P3_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_6 | 6 | P3_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_7 | 7 | P3_16 |  |  |  | J1_14 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_8 | 8 | P3_12 |  |  |  | J1_15 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_9 | 9 | P3_15 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_10 | 10 | P3_31 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_11 | 11 | P3_14 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_12 | 12 | P3_14 |  |  |  | J1_11 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_13 | 13 | P3_13 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_14 | 14 | P3_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_15 | 15 | P3_12 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J1_16 | 16 | P1_14 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

### J2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J2_1 | 1 | P1_4 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_2 | 2 | P1_15 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_3 | 3 | P1_5 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_4 | 4 | P3_17 |  |  |  | J1_5 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_5 | 5 | P2_16 |  |  |  | J2_10 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_6 | 6 | P3_13 |  |  |  | J1_13 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_7 | 7 | P2_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_8 | 8 | P3_15 |  |  |  | J1_9 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_9 | 9 | P2_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_10 | 10 | P2_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_11 | 11 | P2_4 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_12 | 12 | P2_12 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_13 | 13 | P2_5 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_15 | 15 | P2_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_17 | 17 | P2_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_18 | 18 | P0_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_19 | 19 | P1_10 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J2_20 | 20 | P0_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

### J3

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J3_1 | 1 | P2_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_3 | 3 | P2_20 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_5 | 5 | P3_11 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_6 | 6 | P1_29 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_7 | 7 | P3_10 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_9 | 9 | P3_9 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_11 | 11 | P3_8 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_13 | 13 | P3_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J3_15 | 15 | P3_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

### J4

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J4_1 | 1 | P4_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_2 | 2 | P1_10 |  |  |  | J2_19 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_3 | 3 | P2_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_4 | 4 | P2_5 |  |  |  | J2_13 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_5 | 5 | P3_31 |  |  |  | J1_10 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_6 | 6 | P2_3 |  |  |  | J2_17 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_8 | 8 | P2_4 |  |  |  | J2_11 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_10 | 10 | P1_12 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J4_12 | 12 | P1_13 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

### J5

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J5_1 | 1 | P3_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J5_2 | 2 | P3_19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J5_3 | 3 | P3_20 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J5_4 | 4 | P3_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J5_5 | 5 | P3_27 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J5_6 | 6 | P3_28 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

### J6

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J6_1 | 1 | P3_30 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J6_2 | 2 | P3_29 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J6_3 | 3 | P1_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J6_4 | 4 | P1_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J6_5 | 5 | P1_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| J6_6 | 6 | P1_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | P0_2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | P0_3 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXA156 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156#features)
- manual: [UM12121 board manual (PDF)](https://www.nxp.com/docs/en/user-manual/UM12121.pdf)
- datasheet: [MCXAP100M096F60 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXAP100M096F60/page/topics/front_matter1.html)
- part: [Processor product information](https://www.nxp.com/part/MCXA156VLL)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxa156/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
