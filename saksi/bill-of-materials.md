# Saksi - Bill of Materials (planned, not yet tested)

**Buy the sensor first** and bench test it before buying the rest.

| Part | Job |
|---|---|
| DFRobot SEN0376 electrochemical alcohol sensor (0-5 ppm) | the sensor |
| Seeed XIAO nRF52840 | brain, memory, light, charging |
| SHT41 module | humidity and temperature |
| Small DS3231 clock module | date and time |
| Small load switch | powers the sensor off |
| 6x6 mm push button | on, off, mark |
| Coin vibration motor module (with driver) | buzz feedback |
| 3.7 V 400 mAh LiPo with protection | power |
| 22 mm strap and spring bars | wearing it |
| 4 x M2 self-tapping screws | closing the case |

RS Philippines listed the SEN0376 (stock no. 247-3245) at PHP 2,476.15 including VAT on 12/31/26.

## Bench test (before any build)

1. Zero drift in clean air for an hour.
2. Response to weak **ethyl** alcohol vapor (not isopropyl).
3. Bare wrist baseline; keep humidity under the sensor's 90% limit.
4. Only if 1-3 pass: skin test by a consenting adult who already drinks, at home, not driving.
