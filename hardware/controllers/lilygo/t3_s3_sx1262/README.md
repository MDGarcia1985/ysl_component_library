<!-- Generated from definition.yml; SHA-256: 49d32df9bf9ab2b8302bea4a4b68d63dfeeca7c1c689652973e4f4c12ec5da94. Do not edit manually. -->
# LILYGO T3-S3 SX1262

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | lilygo/t3-s3-sx1262 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | LILYGO |
| Legacy aliases | lilygo_t3_s3_sx1262 |
| Named pin records | 21 |
| Interfaces | 6 |
| Verification | not_verified |

**Declared pin capabilities:** battery_adc, boot_switch, conditional_radio_signal, gpio, internal_oled_scl, internal_oled_sda, internal_radio_busy, internal_radio_cs, internal_radio_dio1, internal_radio_miso, internal_radio_mosi, internal_radio_reset, internal_radio_sck, internal_sd_cs, internal_sd_miso, internal_sd_mosi, internal_sd_sck, led, rf

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| radio_model | documented | SX1262 | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| wireless | documented | 2.4 GHz Wi-Fi and Bluetooth LE plus sub-GHz LoRa | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| flash_capacity | documented | dimension: storage; unit: MB; rating kind: nominal; value: 4 | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| psram_capacity | documented | dimension: storage; unit: MB; rating kind: nominal; value: 2 | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| revision_scope | documented | V1.2 and V1.3 share pin allocations but use different charging circuits. | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| oled_present | documented | yes | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |

## Processors

### mcu

**Model:** ESP32-S3FH4R2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Onboard component inventory

| ID | Part | Role | Sources |
| --- | --- | --- | --- |
| radio | SX1262 | LoRa transceiver | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| radio_spi | spi | Not specified | sck: GPIO5; mosi: GPIO6; miso: GPIO3; cs: GPIO7 | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| radio_control | gpio | Not specified | reset: GPIO8; busy: GPIO34; dio1: GPIO33 | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| oled | i2c | Not specified | sda: GPIO18; scl: GPIO17 | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| sd | spi | Not specified | cs: GPIO13; mosi: GPIO11; miso: GPIO2; sck: GPIO14 | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| rf | custom | Not specified | rf: RF | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| qwiic_uart | uart | Not specified | tx: GPIO43; rx: GPIO44 | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPIO5 | Not specified | GPIO5 |  | internal_radio_sck |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO3 | Not specified | GPIO3 |  | internal_radio_miso |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO6 | Not specified | GPIO6 |  | internal_radio_mosi |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO8 | Not specified | GPIO8 |  | internal_radio_reset |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO33 | Not specified | GPIO33 |  | internal_radio_dio1 |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO34 | Not specified | GPIO34 |  | internal_radio_busy |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO7 | Not specified | GPIO7 |  | internal_radio_cs |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO43 | Not specified | GPIO43 |  | gpio |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO44 | Not specified | GPIO44 |  | gpio |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO18 | Not specified | GPIO18 |  | internal_oled_sda |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO17 | Not specified | GPIO17 |  | internal_oled_scl |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO13 | Not specified | GPIO13 |  | internal_sd_cs |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO11 | Not specified | GPIO11 |  | internal_sd_mosi |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO2 | Not specified | GPIO2 |  | internal_sd_miso |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO14 | Not specified | GPIO14 |  | internal_sd_sck |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| RF | Not specified | RF |  | rf |  |  | [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO0 | Not specified | GPIO0 |  | boot_switch |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO1 | Not specified | GPIO1 |  | battery_adc |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO37 | Not specified | GPIO37 |  | led |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO10 | Not specified | GPIO10 |  | conditional_radio_signal |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |
| GPIO21 | Not specified | GPIO21 |  | conditional_radio_signal |  |  | [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md) |

## Constraints and known issues

### antenna

**warning:** Attach the correct frequency-band antenna before RF transmission.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### radio_pins

**warning:** Onboard radio signals are reserved; do not treat them as unconstrained external GPIO.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### battery

**warning:** Board has no BMS; use a protected lithium-ion battery.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### conditional_gpio

**warning:** GPIO10 and GPIO21 connect to radio signals by default; external reuse requires removal of the specific resistors in the manufacturer guide.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [T3-S3 SX1262 board hardware guide](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md)
- pinout: [T3-S3 SX1262 GPIO allocation](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/docs/en/t3_s3_sx1262/t3_s3_sx1262_hw.md)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
