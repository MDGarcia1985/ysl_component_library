<!-- Generated from hardware/**/definition.yml. Do not edit manually. -->
# Hardware catalog

[Repository overview](../README.md) · [Implementation plan](planning/CLI_IMPLEMENTATION_PLAN.md)

Browse reference pages by category and namespace. The catalog uses the migrated definitions and stable IDs. Packaging remains disabled until a later human G4 decision.

| Category | Namespace | ID | Reference page | Definition | Recorded source issues |
| --- | --- | --- | --- | --- | --- |
| actuators | pololu | pololu/micro-metal-gearmotors | [Pololu Micro Metal Gearmotors](../hardware/actuators/pololu/micro_metal_gearmotors/README.md) | [YAML](../hardware/actuators/pololu/micro_metal_gearmotors/definition.yml) | 0 |
| controllers | arduino | arduino/uno-q | [Arduino UNO Q](../hardware/controllers/arduino/uno_q/README.md) | [YAML](../hardware/controllers/arduino/uno_q/definition.yml) | 5 |
| controllers | arduino | arduino/uno-r3 | [Arduino Uno R3](../hardware/controllers/arduino/uno_r3/README.md) | [YAML](../hardware/controllers/arduino/uno_r3/definition.yml) | 0 |
| controllers | arduino | arduino/ventuno-q | [Arduino VENTUNO Q](../hardware/controllers/arduino/ventuno_q/README.md) | [YAML](../hardware/controllers/arduino/ventuno_q/definition.yml) | 6 |
| controllers | heltec | heltec/wifi-lora-32-v3 | [Heltec WiFi LoRa 32 V3](../hardware/controllers/heltec/wifi_lora_32_v3/README.md) | [YAML](../hardware/controllers/heltec/wifi_lora_32_v3/definition.yml) | 0 |
| controllers | heltec | heltec/wireless-stick-lite-v3 | [Heltec Wireless Stick Lite V3](../hardware/controllers/heltec/wireless_stick_lite_v3/README.md) | [YAML](../hardware/controllers/heltec/wireless_stick_lite_v3/definition.yml) | 0 |
| controllers | holybro | holybro/pixhawk-6c | [Pixhawk 6C](../hardware/controllers/holybro/pixhawk_6c/README.md) | [YAML](../hardware/controllers/holybro/pixhawk_6c/definition.yml) | 0 |
| controllers | lilygo | lilygo/t3-s3-sx1262 | [LILYGO T3-S3 SX1262](../hardware/controllers/lilygo/t3_s3_sx1262/README.md) | [YAML](../hardware/controllers/lilygo/t3_s3_sx1262/definition.yml) | 0 |
| controllers | microchip | microchip/attiny-x5 | [ATtiny25 / ATtiny45 / ATtiny85](../hardware/controllers/microchip/attiny_x5/README.md) | [YAML](../hardware/controllers/microchip/attiny_x5/definition.yml) | 0 |
| controllers | seeed | seeed/xiao-esp32s3 | [Seeed Studio XIAO ESP32-S3](../hardware/controllers/seeed/xiao_esp32s3/README.md) | [YAML](../hardware/controllers/seeed/xiao_esp32s3/definition.yml) | 0 |
| controllers | seeed | seeed/xiao-nrf52840 | [Seeed Studio XIAO nRF52840](../hardware/controllers/seeed/xiao_nrf52840/README.md) | [YAML](../hardware/controllers/seeed/xiao_nrf52840/definition.yml) | 0 |
| drivers | ti | ti/l293-family | [L293 / L293D](../hardware/drivers/ti/l293_family/README.md) | [YAML](../hardware/drivers/ti/l293_family/definition.yml) | 0 |
| interfaces | adafruit | adafruit/rfm95w-breakout | [Adafruit RFM95W LoRa radio breakout (3072)](../hardware/interfaces/adafruit/rfm95w_breakout/README.md) | [YAML](../hardware/interfaces/adafruit/rfm95w_breakout/definition.yml) | 0 |
| interfaces | seeed | seeed/wio-sx1262-for-xiao | [Seeed Studio Wio-SX1262 for XIAO (113010003)](../hardware/interfaces/seeed/wio_sx1262_for_xiao/README.md) | [YAML](../hardware/interfaces/seeed/wio_sx1262_for_xiao/definition.yml) | 0 |
| sensors | dfrobot | dfrobot/c1001 | [DFRobot C1001 60 GHz mmWave human detection radar](../hardware/sensors/dfrobot/c1001/README.md) | [YAML](../hardware/sensors/dfrobot/c1001/definition.yml) | 0 |
| sensors | dfrobot | dfrobot/c4001-12m | [DFRobot Gravity C4001 24 GHz mmWave presence and ranging radar (12 m)](../hardware/sensors/dfrobot/c4001_12m/README.md) | [YAML](../hardware/sensors/dfrobot/c4001_12m/definition.yml) | 0 |
| sensors | dfrobot | dfrobot/c4001-25m | [DFRobot C4001 24 GHz mmWave presence and ranging radar (25 m)](../hardware/sensors/dfrobot/c4001_25m/README.md) | [YAML](../hardware/sensors/dfrobot/c4001_25m/definition.yml) | 0 |
| sensors | dfrobot | dfrobot/c4002 | [DFRobot Fermion C4002 24 GHz mmWave presence radar](../hardware/sensors/dfrobot/c4002/README.md) | [YAML](../hardware/sensors/dfrobot/c4002/definition.yml) | 1 |
| sensors | dfrobot | dfrobot/ld2410 | [DFRobot SEN0557 LD2410 24 GHz mmWave human presence radar (6 m)](../hardware/sensors/dfrobot/ld2410/README.md) | [YAML](../hardware/sensors/dfrobot/ld2410/definition.yml) | 1 |
| sensors | dfrobot | dfrobot/sen0306 | [DFRobot SEN0306 24 GHz mmWave distance and spectrum radar](../hardware/sensors/dfrobot/sen0306/README.md) | [YAML](../hardware/sensors/dfrobot/sen0306/definition.yml) | 0 |
| sensors | dfrobot | dfrobot/sen0395 | [DFRobot SEN0395 24 GHz mmWave human presence radar (9 m)](../hardware/sensors/dfrobot/sen0395/README.md) | [YAML](../hardware/sensors/dfrobot/sen0395/definition.yml) | 0 |
| sensors | generic | generic/hc-sr04 | [HC-SR04](../hardware/sensors/generic/hc_sr04/README.md) | [YAML](../hardware/sensors/generic/hc_sr04/definition.yml) | 0 |

## Status

These pages are generated from the migrated definitions. The user approved G3 for the local query contract. The cross-reference is [g3-approval-2026-11-19.md](reviews/g3-approval-2026-11-19.md). This generated page is not that approval.

Regenerate from the repository root:

```shell
python src/ysl_components/reference_pages.py
```

Component README files and this catalog are generated. Guidance under a component `sources/` directory is authored separately. Local queries use `python -m ysl_components` with an explicit catalog path. Packaging is disabled until a later human G4 decision.
