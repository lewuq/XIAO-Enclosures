<div align="center">

# 🟢 XIAO · 青色外壳

[English](README.md) · **简体中文**

**22 款板型 · 87 套外壳 · 开槽或封底 · USB-C 从侧面接入**

![P2S](https://img.shields.io/badge/Bambu_Lab-P2S-122833?style=for-the-badge&labelColor=008789)
![PLA](https://img.shields.io/badge/PLA-0.4_mm-122833?style=for-the-badge&labelColor=008789)
![CAD](https://img.shields.io/badge/STEP-3MF-122833?style=for-the-badge&labelColor=008789)

![Shielded XIAO ESP32-S3 · M2 and Snap](shielded-s3.png)

**XIAO ESP32-S3** · 金属屏蔽罩 · RESET + BOOT · USB-C

</div>

**左** · M2 螺丝版　 **右** · 卡扣吊坠版

板卡、排针与螺丝仅用于装配示意。

<details>
<summary>🔍 ESP32-S3 屏蔽罩特写</summary>

![Shield detail](shield-detail.png)

以 S3 Sense 参考装配中的主板示意标准版，屏蔽罩文字及焊盘作了简化。

</details>

<details>
<summary>🎙️ MG24 Sense · 装配与底槽</summary>

![MG24 Sense exploded comparison](exploded.png)

<img src="models/MG24-Sense/preview.png" width="49%" alt="MG24 Sense"><img src="models/MG24-Sense/bottom.png" width="49%" alt="Headers">

</details>

## 🪟 Window · 屏蔽罩开窗版

![带屏蔽罩的 XIAO ESP32-S3 开窗版](window-xiao.png)

**[ESP32S3 STEP](windows/Window-ESP32S3/Window-ESP32S3.step) · [ESP32S3 3MF](windows/Window-ESP32S3/Window-ESP32S3.3mf) · [全部 21 款开窗版](windows/)**

上盖直接开窗，USB 朝上时，左键固定在左侧，右键固定在右侧，按圆环处即可操作。弹片两侧平行，直边段全长等宽 3.9 mm，厚 0.8 mm，末端为圆头。按压圆环、竖直推杆和板载开关中心对齐。已有旧版 Window 外壳的用户只需重打上盖。可沿用对应型号的 **Closed** 封底底座，保留四个卡扣和吊绳孔。渲染中的屏蔽罩文字经过简化。不同批次的印字位置可能不同，打印前请确认板上有带字屏蔽罩。

ESP32S3 Sense 的相机扩展板会挡住屏蔽罩，因此保留原三版。MG24 Sense 和 nRF54L15 Sense 的开窗版为避开窗口或按键根部，取消了独立蜂窝孔，拾音效果尚未实测。

## 🔩 M2　·　🧵 Snap　·　🟢 Closed　·　🪟 Window

| 版本 | 固定 | 底部 | 吊绳孔 |
|---|---|---|---|
| M2 | 4 × M2 | 双槽 | — |
| Snap | 四卡扣 | 双槽 | Ø3.6 mm |
| **Closed** | 四卡扣 | **无排针槽** | Ø3.6 mm |
| **Window** | 四卡扣 | **无排针槽** | Ø3.6 mm |

**Closed 封底版**适合未焊向下排针的板卡。USB、按键与吊绳孔保留，底面不再露出引脚。封底不防水。

<img src="closed/Closed-MG24-Sense/preview.png" width="49%" alt="Closed MG24 Sense"><img src="closed/Closed-MG24-Sense/bottom.png" width="49%" alt="Closed base without header slots">

<img src="pendants/Snap-MG24-Sense/preview.png" width="49%" alt="Snap case"><img src="pendants/Snap-MG24-Sense/bottom.png" width="49%" alt="Snap underside">

各版外轮廓相同。每个 3MF 只含 **底座 + 上盖**。按键和内侧推柱连着上盖一次打印成型，U 形缝让弹片弯曲。按圆环处即可触发开关。S3 Sense 的两枚按键分列镜头窗两侧。

## 🧭 选板与下载

点击板型名称预览 M2 版，点击 👁 预览 Snap、Closed 或 Window 版。**STEP** 展示装配模型，**3MF** 已将上盖和底座分件摆盘。

| XIAO | 按键 | 顶面 | 🔩 M2 | 🧵 Snap | 🟢 Closed | 🪟 Window |
|:--|:--:|:--|:--|:--|:--|:--|
| [CH32X035](models/CH32X035/preview.png) | 2 | 弹键 | [STEP](models/CH32X035/CH32X035.step) · [3MF](models/CH32X035/CH32X035.3mf) | [👁](pendants/Snap-CH32X035/preview.png) [STEP](pendants/Snap-CH32X035/Snap-CH32X035.step) · [3MF](pendants/Snap-CH32X035/Snap-CH32X035.3mf) | [👁](closed/Closed-CH32X035/preview.png) [STEP](closed/Closed-CH32X035/Closed-CH32X035.step) · [3MF](closed/Closed-CH32X035/Closed-CH32X035.3mf) | [👁](windows/Window-CH32X035/preview.png) [STEP](windows/Window-CH32X035/Window-CH32X035.step) · [3MF](windows/Window-CH32X035/Window-CH32X035.3mf) |
| [ESP32C3](models/ESP32C3/preview.png) | 2 | 弹键 | [STEP](models/ESP32C3/ESP32C3.step) · [3MF](models/ESP32C3/ESP32C3.3mf) | [👁](pendants/Snap-ESP32C3/preview.png) [STEP](pendants/Snap-ESP32C3/Snap-ESP32C3.step) · [3MF](pendants/Snap-ESP32C3/Snap-ESP32C3.3mf) | [👁](closed/Closed-ESP32C3/preview.png) [STEP](closed/Closed-ESP32C3/Closed-ESP32C3.step) · [3MF](closed/Closed-ESP32C3/Closed-ESP32C3.3mf) | [👁](windows/Window-ESP32C3/preview.png) [STEP](windows/Window-ESP32C3/Window-ESP32C3.step) · [3MF](windows/Window-ESP32C3/Window-ESP32C3.3mf) |
| [ESP32C5](models/ESP32C5/preview.png) | 2 | 弹键 | [STEP](models/ESP32C5/ESP32C5.step) · [3MF](models/ESP32C5/ESP32C5.3mf) | [👁](pendants/Snap-ESP32C5/preview.png) [STEP](pendants/Snap-ESP32C5/Snap-ESP32C5.step) · [3MF](pendants/Snap-ESP32C5/Snap-ESP32C5.3mf) | [👁](closed/Closed-ESP32C5/preview.png) [STEP](closed/Closed-ESP32C5/Closed-ESP32C5.step) · [3MF](closed/Closed-ESP32C5/Closed-ESP32C5.3mf) | [👁](windows/Window-ESP32C5/preview.png) [STEP](windows/Window-ESP32C5/Window-ESP32C5.step) · [3MF](windows/Window-ESP32C5/Window-ESP32C5.3mf) |
| [ESP32C6](models/ESP32C6/preview.png) | 2 | 弹键 | [STEP](models/ESP32C6/ESP32C6.step) · [3MF](models/ESP32C6/ESP32C6.3mf) | [👁](pendants/Snap-ESP32C6/preview.png) [STEP](pendants/Snap-ESP32C6/Snap-ESP32C6.step) · [3MF](pendants/Snap-ESP32C6/Snap-ESP32C6.3mf) | [👁](closed/Closed-ESP32C6/preview.png) [STEP](closed/Closed-ESP32C6/Closed-ESP32C6.step) · [3MF](closed/Closed-ESP32C6/Closed-ESP32C6.3mf) | [👁](windows/Window-ESP32C6/preview.png) [STEP](windows/Window-ESP32C6/Window-ESP32C6.step) · [3MF](windows/Window-ESP32C6/Window-ESP32C6.3mf) |
| [ESP32S3](models/ESP32S3/preview.png) | 2 | 弹键 | [STEP](models/ESP32S3/ESP32S3.step) · [3MF](models/ESP32S3/ESP32S3.3mf) | [👁](pendants/Snap-ESP32S3/preview.png) [STEP](pendants/Snap-ESP32S3/Snap-ESP32S3.step) · [3MF](pendants/Snap-ESP32S3/Snap-ESP32S3.3mf) | [👁](closed/Closed-ESP32S3/preview.png) [STEP](closed/Closed-ESP32S3/Closed-ESP32S3.step) · [3MF](closed/Closed-ESP32S3/Closed-ESP32S3.3mf) | [👁](windows/Window-ESP32S3/preview.png) [STEP](windows/Window-ESP32S3/Window-ESP32S3.step) · [3MF](windows/Window-ESP32S3/Window-ESP32S3.3mf) |
| [ESP32S3-Plus](models/ESP32S3-Plus/preview.png) | 2 | 弹键 | [STEP](models/ESP32S3-Plus/ESP32S3-Plus.step) · [3MF](models/ESP32S3-Plus/ESP32S3-Plus.3mf) | [👁](pendants/Snap-ESP32S3-Plus/preview.png) [STEP](pendants/Snap-ESP32S3-Plus/Snap-ESP32S3-Plus.step) · [3MF](pendants/Snap-ESP32S3-Plus/Snap-ESP32S3-Plus.3mf) | [👁](closed/Closed-ESP32S3-Plus/preview.png) [STEP](closed/Closed-ESP32S3-Plus/Closed-ESP32S3-Plus.step) · [3MF](closed/Closed-ESP32S3-Plus/Closed-ESP32S3-Plus.3mf) | [👁](windows/Window-ESP32S3-Plus/preview.png) [STEP](windows/Window-ESP32S3-Plus/Window-ESP32S3-Plus.step) · [3MF](windows/Window-ESP32S3-Plus/Window-ESP32S3-Plus.3mf) |
| [ESP32S3-Sense](models/ESP32S3-Sense/preview.png) | 2 | 📷 + 🎙️ | [STEP](models/ESP32S3-Sense/ESP32S3-Sense.step) · [3MF](models/ESP32S3-Sense/ESP32S3-Sense.3mf) | [👁](pendants/Snap-ESP32S3-Sense/preview.png) [STEP](pendants/Snap-ESP32S3-Sense/Snap-ESP32S3-Sense.step) · [3MF](pendants/Snap-ESP32S3-Sense/Snap-ESP32S3-Sense.3mf) | [👁](closed/Closed-ESP32S3-Sense/preview.png) [STEP](closed/Closed-ESP32S3-Sense/Closed-ESP32S3-Sense.step) · [3MF](closed/Closed-ESP32S3-Sense/Closed-ESP32S3-Sense.3mf) | — |
| [MG24](models/MG24/preview.png) | 1 | 弹键 | [STEP](models/MG24/MG24.step) · [3MF](models/MG24/MG24.3mf) | [👁](pendants/Snap-MG24/preview.png) [STEP](pendants/Snap-MG24/Snap-MG24.step) · [3MF](pendants/Snap-MG24/Snap-MG24.3mf) | [👁](closed/Closed-MG24/preview.png) [STEP](closed/Closed-MG24/Closed-MG24.step) · [3MF](closed/Closed-MG24/Closed-MG24.3mf) | [👁](windows/Window-MG24/preview.png) [STEP](windows/Window-MG24/Window-MG24.step) · [3MF](windows/Window-MG24/Window-MG24.3mf) |
| [MG24-Sense](models/MG24-Sense/preview.png) | 1 | 🎙️ 蜂窝 | [STEP](models/MG24-Sense/MG24-Sense.step) · [3MF](models/MG24-Sense/MG24-Sense.3mf) | [👁](pendants/Snap-MG24-Sense/preview.png) [STEP](pendants/Snap-MG24-Sense/Snap-MG24-Sense.step) · [3MF](pendants/Snap-MG24-Sense/Snap-MG24-Sense.3mf) | [👁](closed/Closed-MG24-Sense/preview.png) [STEP](closed/Closed-MG24-Sense/Closed-MG24-Sense.step) · [3MF](closed/Closed-MG24-Sense/Closed-MG24-Sense.3mf) | [👁](windows/Window-MG24-Sense/preview.png) [STEP](windows/Window-MG24-Sense/Window-MG24-Sense.step) · [3MF](windows/Window-MG24-Sense/Window-MG24-Sense.3mf) |
| [nRF52840](models/nRF52840/preview.png) | 1 | 弹键 | [STEP](models/nRF52840/nRF52840.step) · [3MF](models/nRF52840/nRF52840.3mf) | [👁](pendants/Snap-nRF52840/preview.png) [STEP](pendants/Snap-nRF52840/Snap-nRF52840.step) · [3MF](pendants/Snap-nRF52840/Snap-nRF52840.3mf) | [👁](closed/Closed-nRF52840/preview.png) [STEP](closed/Closed-nRF52840/Closed-nRF52840.step) · [3MF](closed/Closed-nRF52840/Closed-nRF52840.3mf) | [👁](windows/Window-nRF52840/preview.png) [STEP](windows/Window-nRF52840/Window-nRF52840.step) · [3MF](windows/Window-nRF52840/Window-nRF52840.3mf) |
| [nRF52840-Plus](models/nRF52840-Plus/preview.png) | 1 | 弹键 | [STEP](models/nRF52840-Plus/nRF52840-Plus.step) · [3MF](models/nRF52840-Plus/nRF52840-Plus.3mf) | [👁](pendants/Snap-nRF52840-Plus/preview.png) [STEP](pendants/Snap-nRF52840-Plus/Snap-nRF52840-Plus.step) · [3MF](pendants/Snap-nRF52840-Plus/Snap-nRF52840-Plus.3mf) | [👁](closed/Closed-nRF52840-Plus/preview.png) [STEP](closed/Closed-nRF52840-Plus/Closed-nRF52840-Plus.step) · [3MF](closed/Closed-nRF52840-Plus/Closed-nRF52840-Plus.3mf) | [👁](windows/Window-nRF52840-Plus/preview.png) [STEP](windows/Window-nRF52840-Plus/Window-nRF52840-Plus.step) · [3MF](windows/Window-nRF52840-Plus/Window-nRF52840-Plus.3mf) |
| [nRF52840-Sense](models/nRF52840-Sense/preview.png) | 1 | 🎙️ 蜂窝 | [STEP](models/nRF52840-Sense/nRF52840-Sense.step) · [3MF](models/nRF52840-Sense/nRF52840-Sense.3mf) | [👁](pendants/Snap-nRF52840-Sense/preview.png) [STEP](pendants/Snap-nRF52840-Sense/Snap-nRF52840-Sense.step) · [3MF](pendants/Snap-nRF52840-Sense/Snap-nRF52840-Sense.3mf) | [👁](closed/Closed-nRF52840-Sense/preview.png) [STEP](closed/Closed-nRF52840-Sense/Closed-nRF52840-Sense.step) · [3MF](closed/Closed-nRF52840-Sense/Closed-nRF52840-Sense.3mf) | [👁](windows/Window-nRF52840-Sense/preview.png) [STEP](windows/Window-nRF52840-Sense/Window-nRF52840-Sense.step) · [3MF](windows/Window-nRF52840-Sense/Window-nRF52840-Sense.3mf) |
| [nRF52840-Sense-Plus](models/nRF52840-Sense-Plus/preview.png) | 1 | 🎙️ 蜂窝 | [STEP](models/nRF52840-Sense-Plus/nRF52840-Sense-Plus.step) · [3MF](models/nRF52840-Sense-Plus/nRF52840-Sense-Plus.3mf) | [👁](pendants/Snap-nRF52840-Sense-Plus/preview.png) [STEP](pendants/Snap-nRF52840-Sense-Plus/Snap-nRF52840-Sense-Plus.step) · [3MF](pendants/Snap-nRF52840-Sense-Plus/Snap-nRF52840-Sense-Plus.3mf) | [👁](closed/Closed-nRF52840-Sense-Plus/preview.png) [STEP](closed/Closed-nRF52840-Sense-Plus/Closed-nRF52840-Sense-Plus.step) · [3MF](closed/Closed-nRF52840-Sense-Plus/Closed-nRF52840-Sense-Plus.3mf) | [👁](windows/Window-nRF52840-Sense-Plus/preview.png) [STEP](windows/Window-nRF52840-Sense-Plus/Window-nRF52840-Sense-Plus.step) · [3MF](windows/Window-nRF52840-Sense-Plus/Window-nRF52840-Sense-Plus.3mf) |
| [nRF54L15](models/nRF54L15/preview.png) | 2 | 弹键 | [STEP](models/nRF54L15/nRF54L15.step) · [3MF](models/nRF54L15/nRF54L15.3mf) | [👁](pendants/Snap-nRF54L15/preview.png) [STEP](pendants/Snap-nRF54L15/Snap-nRF54L15.step) · [3MF](pendants/Snap-nRF54L15/Snap-nRF54L15.3mf) | [👁](closed/Closed-nRF54L15/preview.png) [STEP](closed/Closed-nRF54L15/Closed-nRF54L15.step) · [3MF](closed/Closed-nRF54L15/Closed-nRF54L15.3mf) | [👁](windows/Window-nRF54L15/preview.png) [STEP](windows/Window-nRF54L15/Window-nRF54L15.step) · [3MF](windows/Window-nRF54L15/Window-nRF54L15.3mf) |
| [nRF54L15-Sense](models/nRF54L15-Sense/preview.png) | 2 | 🎙️ 蜂窝 | [STEP](models/nRF54L15-Sense/nRF54L15-Sense.step) · [3MF](models/nRF54L15-Sense/nRF54L15-Sense.3mf) | [👁](pendants/Snap-nRF54L15-Sense/preview.png) [STEP](pendants/Snap-nRF54L15-Sense/Snap-nRF54L15-Sense.step) · [3MF](pendants/Snap-nRF54L15-Sense/Snap-nRF54L15-Sense.3mf) | [👁](closed/Closed-nRF54L15-Sense/preview.png) [STEP](closed/Closed-nRF54L15-Sense/Closed-nRF54L15-Sense.step) · [3MF](closed/Closed-nRF54L15-Sense/Closed-nRF54L15-Sense.3mf) | [👁](windows/Window-nRF54L15-Sense/preview.png) [STEP](windows/Window-nRF54L15-Sense/Window-nRF54L15-Sense.step) · [3MF](windows/Window-nRF54L15-Sense/Window-nRF54L15-Sense.3mf) |
| [nRF54LM20A](models/nRF54LM20A/preview.png) | 2 | 弹键 | [STEP](models/nRF54LM20A/nRF54LM20A.step) · [3MF](models/nRF54LM20A/nRF54LM20A.3mf) | [👁](pendants/Snap-nRF54LM20A/preview.png) [STEP](pendants/Snap-nRF54LM20A/Snap-nRF54LM20A.step) · [3MF](pendants/Snap-nRF54LM20A/Snap-nRF54LM20A.3mf) | [👁](closed/Closed-nRF54LM20A/preview.png) [STEP](closed/Closed-nRF54LM20A/Closed-nRF54LM20A.step) · [3MF](closed/Closed-nRF54LM20A/Closed-nRF54LM20A.3mf) | [👁](windows/Window-nRF54LM20A/preview.png) [STEP](windows/Window-nRF54LM20A/Window-nRF54LM20A.step) · [3MF](windows/Window-nRF54LM20A/Window-nRF54LM20A.3mf) |
| [nRF54LM20A-Sense](models/nRF54LM20A-Sense/preview.png) | 2 | 🎙️ 蜂窝 | [STEP](models/nRF54LM20A-Sense/nRF54LM20A-Sense.step) · [3MF](models/nRF54LM20A-Sense/nRF54LM20A-Sense.3mf) | [👁](pendants/Snap-nRF54LM20A-Sense/preview.png) [STEP](pendants/Snap-nRF54LM20A-Sense/Snap-nRF54LM20A-Sense.step) · [3MF](pendants/Snap-nRF54LM20A-Sense/Snap-nRF54LM20A-Sense.3mf) | [👁](closed/Closed-nRF54LM20A-Sense/preview.png) [STEP](closed/Closed-nRF54LM20A-Sense/Closed-nRF54LM20A-Sense.step) · [3MF](closed/Closed-nRF54LM20A-Sense/Closed-nRF54LM20A-Sense.3mf) | [👁](windows/Window-nRF54LM20A-Sense/preview.png) [STEP](windows/Window-nRF54LM20A-Sense/Window-nRF54LM20A-Sense.step) · [3MF](windows/Window-nRF54LM20A-Sense/Window-nRF54LM20A-Sense.3mf) |
| [RA4M1](models/RA4M1/preview.png) | 2 | 弹键 | [STEP](models/RA4M1/RA4M1.step) · [3MF](models/RA4M1/RA4M1.3mf) | [👁](pendants/Snap-RA4M1/preview.png) [STEP](pendants/Snap-RA4M1/Snap-RA4M1.step) · [3MF](pendants/Snap-RA4M1/Snap-RA4M1.3mf) | [👁](closed/Closed-RA4M1/preview.png) [STEP](closed/Closed-RA4M1/Closed-RA4M1.step) · [3MF](closed/Closed-RA4M1/Closed-RA4M1.3mf) | [👁](windows/Window-RA4M1/preview.png) [STEP](windows/Window-RA4M1/Window-RA4M1.step) · [3MF](windows/Window-RA4M1/Window-RA4M1.3mf) |
| [RP2040](models/RP2040/preview.png) | 2 | 弹键 | [STEP](models/RP2040/RP2040.step) · [3MF](models/RP2040/RP2040.3mf) | [👁](pendants/Snap-RP2040/preview.png) [STEP](pendants/Snap-RP2040/Snap-RP2040.step) · [3MF](pendants/Snap-RP2040/Snap-RP2040.3mf) | [👁](closed/Closed-RP2040/preview.png) [STEP](closed/Closed-RP2040/Closed-RP2040.step) · [3MF](closed/Closed-RP2040/Closed-RP2040.3mf) | [👁](windows/Window-RP2040/preview.png) [STEP](windows/Window-RP2040/Window-RP2040.step) · [3MF](windows/Window-RP2040/Window-RP2040.3mf) |
| [RP2350](models/RP2350/preview.png) | 2 | 弹键 | [STEP](models/RP2350/RP2350.step) · [3MF](models/RP2350/RP2350.3mf) | [👁](pendants/Snap-RP2350/preview.png) [STEP](pendants/Snap-RP2350/Snap-RP2350.step) · [3MF](pendants/Snap-RP2350/Snap-RP2350.3mf) | [👁](closed/Closed-RP2350/preview.png) [STEP](closed/Closed-RP2350/Closed-RP2350.step) · [3MF](closed/Closed-RP2350/Closed-RP2350.3mf) | [👁](windows/Window-RP2350/preview.png) [STEP](windows/Window-RP2350/Window-RP2350.step) · [3MF](windows/Window-RP2350/Window-RP2350.3mf) |
| [SAMD21](models/SAMD21/preview.png) | 1 | 弹键 | [STEP](models/SAMD21/SAMD21.step) · [3MF](models/SAMD21/SAMD21.3mf) | [👁](pendants/Snap-SAMD21/preview.png) [STEP](pendants/Snap-SAMD21/Snap-SAMD21.step) · [3MF](pendants/Snap-SAMD21/Snap-SAMD21.3mf) | [👁](closed/Closed-SAMD21/preview.png) [STEP](closed/Closed-SAMD21/Closed-SAMD21.step) · [3MF](closed/Closed-SAMD21/Closed-SAMD21.3mf) | [👁](windows/Window-SAMD21/preview.png) [STEP](windows/Window-SAMD21/Window-SAMD21.step) · [3MF](windows/Window-SAMD21/Window-SAMD21.3mf) |
| [STM32C5](models/STM32C5/preview.png) | 2 | 弹键 | [STEP](models/STM32C5/STM32C5.step) · [3MF](models/STM32C5/STM32C5.3mf) | [👁](pendants/Snap-STM32C5/preview.png) [STEP](pendants/Snap-STM32C5/Snap-STM32C5.step) · [3MF](pendants/Snap-STM32C5/Snap-STM32C5.3mf) | [👁](closed/Closed-STM32C5/preview.png) [STEP](closed/Closed-STM32C5/Closed-STM32C5.step) · [3MF](closed/Closed-STM32C5/Closed-STM32C5.3mf) | [👁](windows/Window-STM32C5/preview.png) [STEP](windows/Window-STM32C5/Window-STM32C5.step) · [3MF](windows/Window-STM32C5/Window-STM32C5.3mf) |

## 📷 ESP32S3 Sense

![S3 Sense · M2 and Snap assembly](exploded-s3.png)

<img src="models/ESP32S3-Sense/preview.png" width="49%" alt="S3 Sense M2"><img src="pendants/Snap-ESP32S3-Sense/preview.png" width="49%" alt="S3 Sense Snap">

**15.2 mm** 高的上盖与底座组合采用 **11.2 × 11.2 mm** 镜头窗。参考板模型与顶盖内表面的最小间隙约为 1.6 mm。

[🔩 M2 底面](models/ESP32S3-Sense/bottom.png) · [🧵 Snap 底面](pendants/Snap-ESP32S3-Sense/bottom.png) · [🟢 Closed 底面](closed/Closed-ESP32S3-Sense/bottom.png)

**双键装配**

![S3 Sense 上盖内侧的加宽压脚](s3-sense-buttons.png)

**更换上盖** · BOOT 和 RESET 的压脚从直径 1.3 mm 的圆头改为 3.3 × 1.48 mm 的平底压脚。已有 15.2 mm 双键版的用户可以沿用底座。打开对应的 3MF，从打印板移除 **Base**，只打印 **Cover**。固定前分别轻按两键，确认都能回弹。

两枚偏置推杆分别触发 BOOT 和 RESET。参考板上，推杆与开关静态间隙约 0.14 mm。前述 1.6 mm 是相机组件到顶板的间隙，不代表按键周围的余量。

1. 先将板卡和上盖配合，再装底座。俯视板卡，USB 朝右，偏置的镜头中心略靠上。
2. 将上盖向上侧长边偏移约 1.3 mm，让该边低约 13°。先让这侧推杆从相机排线外缘绕过，再平移回中，边轻放边回正。
3. 确认两根推杆都对准开关、排线自由、按键回弹后再锁紧。**切勿垂直硬压。** 以上数值来自参考模型，若遇阻力请退回检查。

## 📏 减少晃动

除带摄像头的 ESP32S3 Sense 外，上盖降低 1.2 mm。板槽为 21.26 × 18.08 mm，板边限位按标称板厚预留 0.05 mm。USB 上方增加限位台，标准 ESP32S3 与 Plus 的限位面距壳底 7.78 mm，其他非相机款为 8.24 mm。nRF54LM20A 系列在板槽两侧和 USB 焊脚处做了局部避让。USB-C 插座的实际高度随板型与批次而异，首次合盖请检查按键回弹与插头插入深度。如果合盖需要硬压，请先检查插座和板边是否受力。

## 🛠️ 打印与装配

| 项目 | 规格 |
|---|---|
| 🖨️ Bambu Studio | P2S · 0.4 mm · Bambu PLA Basic · 0.20 mm Standard |
| 🎨 色号 | 青色 · #12C9CA · 单色打印 |
| 📐 外形尺寸 | 27 × 30.6 × 10.6 mm · S3 Sense 29.3 × 30.6 × 15.2 mm |
| ⚡ 排针 | 2 × 7 · 2.54 mm 间距 · 15.24 mm 排距 · 18.8 × 3.5 mm 开槽 |
| 🔩 仅螺丝版 | 4 × M2 × 6 mm · Ø2.3 mm 通孔 · Ø4.2 × 1.8 mm 沉孔 · Ø1.7 mm 底孔 |

1. **打印**　以项目方式打开 3MF，核对上表预设。底座朝下、上盖外表面贴床。
2. **开槽版试装**　排针从底座双槽穿出。检查塑料排针座宽度和针脚露出长度，再插入母座。
3. **检查按键**　清理 0.7 mm 的 U 形缝，保留根部连接。轻按圆环检查回弹。
4. **合盖**
   - **🧵 Snap / 🟢 Closed / 🪟 Window**　对齐 USB 和两半圆孔，均匀按压两侧至四个卡扣入位。检查侧窗内的倒钩，再将细绳穿过 Ø3.6 mm 通孔。拆卸前取下吊绳，逐个向内轻推侧窗中的倒钩。
   - **🔩 M2**　对齐 USB 后从底部交叉拧入低头塑料自攻螺丝。轻拧至合缝，检查按键能否回弹。

> **SAMD21** 使用复位焊盘。键柱末端需另贴约 0.6 mm 厚的导电硅胶触点，确保松手时焊盘断开。

## 🔬 验证范围

模型已检查实体有效性、零件间干涉和封闭网格。MG24 Sense 与 ESP32S3 Sense 另与参考板 STEP 做过干涉检查。尚未实物打印。卡扣松紧、PLA 弹片寿命及吊孔承载力需试打验证。请先试打一套，重点检查板厚、键程、USB 插头和镜头视场。开槽款 Plus 版只引出标准两排针，nRF52840 Plus 的按键与麦克风沿用标准版坐标。需要外接天线时，合盖前确认走线空间。

## 🧩 源文件

Python 3.11 · CadQuery 2.8 · trimesh 5.2 · Blender 5.3 · PNG 1100 × 700

```powershell
python -m pip install cadquery==2.8.0 trimesh==5.2.5
python build.py
blender -b -P render.py
```

仅生成一个型号时，依次运行 `python build.py MG24-Sense` 和 `blender -b -P render.py -- MG24-Sense`。

📚 [Seeed XIAO 系列](https://wiki.seeedstudio.com/SeeedStudio_XIAO_Series_Introduction/) · [硬件资料](SOURCES.md)
