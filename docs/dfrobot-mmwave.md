# Choosing a DFRobot mmWave module

Use the SKU on the product label to select a board. The two C4001 boards share a model name, but have different connectors and host interfaces. Each model link opens the YSL reference page. Each SKU links to DFRobot's pinout and specifications.

| Module | DFRobot SKU | Documented use and range | Host connection |
| --- | --- | --- | --- |
| [C1001](../hardware/sensors/dfrobot/c1001/README.md) | [SEN0623](https://wiki.dfrobot.com/sen0623/) | General detection to 11 m. Sleep sensing at 0.4–2.5 m and respiration or heartbeat at 0.4–1.5 m from the chest. | UART, IO1 and IO2 |
| [Gravity C4001](../hardware/sensors/dfrobot/c4001_12m/README.md) | [SEN0610](https://wiki.dfrobot.com/sen0610/) | Presence to 8 m, motion to 12 m, ranging from 1.2–12 m | Select UART or I²C on the same two signals |
| [C4001](../hardware/sensors/dfrobot/c4001_25m/README.md) | [SEN0609](https://wiki.dfrobot.com/sen0609/) | Presence to 16 m, motion to 25 m, ranging from 1.2–25 m | UART and OUT |
| [Fermion C4002](../hardware/sensors/dfrobot/c4002/README.md) | [SEN0691](https://wiki.dfrobot.com/sen0691/) | Motion to 11 m, configurable distance gates, disputed static range | UART and OUT |
| [LD2410](../hardware/sensors/dfrobot/ld2410/README.md) | [SEN0557](https://wiki.dfrobot.com/sen0557/) | Presence from 0.75–6 m | UART and OUT |
| [Distance radar](../hardware/sensors/dfrobot/sen0306/README.md) | [SEN0306](https://wiki.dfrobot.com/sen0306/) | Distance from 0.5–20 m with optional spectral data | UART TX only, ground MODE for spectrum |
| [Presence radar](../hardware/sensors/dfrobot/sen0395/README.md) | [SEN0395](https://wiki.dfrobot.com/sen0395/) | Presence to 9 m, up to four sensing segments | UART, GPIO1 and GPIO2 |

## Query the source catalog

After [source setup](../README.md), run these commands at the repository root.

```shell
python -m ysl_components --catalog . search --text mmWave
python -m ysl_components --catalog . search --text C4001
python -m ysl_components --catalog . show SEN0623
python -m ysl_components --catalog . interface SEN0610 i2c
python -m ysl_components --catalog . interface SEN0609 uart
```

Use the adjacent `definition.json` for numeric facts and their source references. A conflicting fact has separate claims and no selected value. A missing logic threshold cannot be inferred from the supply voltage.

## Check before integration

- **SEN0609**. The [V1 datasheet](https://dfimg.dfrobot.com/wiki/20522/SEN0609_gravity-c4001-24ghz-mmwave-human-presence-detection-sensor_datasheet_V1.pdf) gives a maximum speed of 3 m/s. The [product page](https://www.dfrobot.com/product-2793.html) gives 10 m/s. The PDF also lists both 9600 and 115200 baud. Verify the configured rate. The [family reference](https://wiki.dfrobot.com/sen0609/docs/20935) describes I²C, but the five-pin board exposes no documented SDA or SCL.
- **SEN0691**. The [product specification](https://www.dfrobot.com/product-3081.html) gives 10 m for static detection and the [library README](https://github.com/DFRobot/DFRobot_C4002) gives 11 m. The [gate settings](https://wiki.dfrobot.com/sen0691/docs/23398) describe configuration spans. They do not establish detection performance.
- **SEN0557**. The SKU lists 5–12 V. The [protocol guide](https://dfimg.dfrobot.com/nobody/wiki/3b1c7de28d8343b114c3ab6057f817e2.pdf) calls for 5 V and repeats a TX label. Use the nominal 5 V supply and verify wire colors against the SKU pinout.
- **SEN0306 and SEN0395**. The wiki and store disagree about the [SEN0306 storage temperature](https://www.dfrobot.com/product-1882.html) and [SEN0395 transmit power](https://www.dfrobot.com/product-2282.html). Check the revision before relying on either limit.

All entries describe manufacturer documentation. No modules have been bench-tested for this catalog update.
