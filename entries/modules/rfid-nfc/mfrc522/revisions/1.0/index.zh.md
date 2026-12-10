# MFRC522 v1.0（MFRC52201HN1）

MFRC522 的原始硅片修订版。与后续修订版具有相同的引脚、封装（HVQFN32）、
电气范围和主机接口（SPI/I2C/UART）。

引脚图描绘的是**裸 HVQFN-32 IC 的俯视图**，而不是常见 RC522 转接板上的
八引脚排针。引脚 24–31 在 SPI、I2C 和 UART 模式下具有不同作用。请根据
[NXP MFRC522 数据手册](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)
选择接口并连接这些共享引脚。连接引脚图中显示的所有电源和地域，并遵循
数据手册中针对 OSCIN/OSCOUT、TX1/TX2 和 RX 的振荡器与天线匹配电路。

已被[2.0 版](../../index.md)（`MFRC52202HN1`）取代，后者提高了读卡器 IC
在恶劣条件下的稳定性，增加了定时器预分频器，并修复了设置 `RxMultiple`
时的 CRC 处理。
