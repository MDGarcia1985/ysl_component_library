<!-- Generated from definition.yml; SHA-256: 1b5bd1c4c9dcffb65e4df388e9499400fdf2e6bf66b32aa0a93df739931a5e9b. Do not edit manually. -->
# Seeed Studio XIAO nRF52840

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | seeed/xiao-nrf52840 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | Seeed Studio |
| Legacy aliases | seeed_xiao_nrf52840 |
| Named pin records | 14 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** adc, gpio, ground_reference, i2c_scl, i2c_sda, power, pwm, spi_miso, spi_mosi, spi_sck, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3 | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| lo_ra_onboard | documented | no | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| bluetooth | documented | Bluetooth LE | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| wifi | documented | no | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |

## Processors

### mcu

**Model:** nRF52840

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | tx: D6; rx: D7 | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| i2c | i2c | Not specified | sda: D4; scl: D5 | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| spi | spi | Not specified | sck: D8; miso: D9; mosi: D10 | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| power | power | Not specified | vbus: VBUS; ground: GND; regulated output: 3V3 | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| LEFT | header | 7 | Not specified | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| RIGHT | header | 7 | Not specified | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D0 | Not specified | P0.02 |  | gpio, adc, pwm |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D1 | Not specified | P0.03 |  | gpio, adc, pwm |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D2 | Not specified | P0.28 |  | gpio, adc, pwm |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D3 | Not specified | P0.29 |  | gpio, adc, pwm |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D4 | Not specified | P0.04 |  | gpio, adc, pwm, i2c_sda |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D5 | Not specified | P0.05 |  | gpio, adc, pwm, i2c_scl |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D6 | Not specified | P1.11 |  | gpio, pwm, uart_tx |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D7 | Not specified | P1.12 |  | gpio, pwm, uart_rx |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D8 | Not specified | P1.13 |  | gpio, pwm, spi_sck |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D9 | Not specified | P1.14 |  | gpio, pwm, spi_miso |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| D10 | Not specified | P1.15 |  | gpio, pwm, spi_mosi |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| VBUS | Not specified | 5V |  | power | 5V |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| GND | Not specified | GND |  | ground_reference |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |
| 3V3 | Not specified | 3V3_OUT |  | power |  |  | [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/) |

## Constraints and known issues

### logic

**warning:** Use 3.3 V IO; verify tolerance and power direction before interfacing.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [XIAO nRF52840 hardware pin mapping](https://wiki.seeedstudio.com/XIAO-BLE-Sense-Pin-Multiplexing/)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
