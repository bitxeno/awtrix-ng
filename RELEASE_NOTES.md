**Added**

- **`rainbow` in notifications.** Set `"rainbow": true` and the text is painted one solid hue per character - a static rainbow that never shifts, the AWTRIX 3 way. `{"text":"PARTY","rainbow":true}` works over HTTP, MQTT and in a script's `notify()`. This is distinct from the palette ramp (`"palette":"Rainbow"` + `"textColor":"palette"`), which tints a single glyph with several colours and stays animated; `rainbow` keeps each character a single, fixed colour.
- **CJK font support.** The panel font now covers the 3500 level-1 standard Chinese characters, so `text` in Chinese renders natively instead of as blank rows.

**Fixed**
- The **Web UI survived an unsupported timezone** was only half there: the System page could still go blank when the configured timezone is unknown to the browser. The page now stays alive.

---

**Which file do I need?**

| Your board | Update a running AWTRIX NG | First install over USB |
|---|---|---|
| Classic ESP32 - Ulanzi TC001, AWTRIX 2 conversions, most DIY | `firmware-awtrix-ng.bin` | `usb-awtrix-ng-<flash>.bin` |
| ESP32-S3, octal PSRAM (`N8R8`, `N16R8`) or no PSRAM | `firmware-awtrix-ng-s3-octal.bin` | `usb-awtrix-ng-s3-octal-<flash>.bin` |
| ESP32-S3, quad PSRAM (`N8R2`, `N16R2`, `N4R2`) | `firmware-awtrix-ng-s3-quad.bin` | `usb-awtrix-ng-s3-quad-<flash>.bin` |
