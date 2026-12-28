# Communicating with the Device — `bueller`

This guide lists the ways to talk to the first-generation Fire TV from a computer, from safest to
most invasive. It covers **stock Fire OS 5 only**. It does not describe flashing, unlocking,
repartitioning, or hardware access below the operating system. Those topics are gated by the
[boot process research](../research/boot-process.md) and the safety rule in that document.

Evidence labels follow the [README](../../README.md).

## 1. Network ADB (recommended starting point)

This is the official developer channel and the one most documentation and tooling assume.

**Setup on the device (Fire OS 5):**

1. Settings → Device (or My Fire TV) → Developer Options.
2. Turn on **ADB Debugging**.
3. Turn on **Apps from Unknown Sources** if you plan to install APKs.
4. Note the IP address under Settings → Device (or My Fire TV) → About → Network.

**Connect from the computer** (same network as the device):

```
adb connect <device-ip>:5555
adb devices
```

Amazon documents ports in the 5555–5585 range. The first connection shows an "Allow USB
debugging?" prompt on the TV; tick "Always allow from this computer" to avoid repeating it.

- *Verified* — Amazon Developer, "Connect to Fire TV Through ADB" (applies to Fire TV devices in
  general).
- *Reported* — on the 2015 Fire OS 5 developer preview, network ADB was described as buggy: the
  connection sometimes had to be toggled off and on. Check whether this still applies on 5.2.7.4.
- *Unknown* — whether the menu path on the 1st-gen Fire OS 5 UI matches the documented path exactly.

## 2. USB ADB (Gen 1 and 2, with an A-to-A cable)

Amazon's documentation says USB debugging works on Fire TV Gen 1 and Gen 2 with an A-to-A USB cable.
*Verified* — Amazon Developer, "Connect to Fire TV Through ADB."

- Turn on **USB Debugging** under the same Developer Options menu.
- While USB debugging is on, the USB port cannot be used for storage or input devices.
- On Windows, a dedicated USB driver is required. *Verified* — Amazon Developer.

## 3. Developer tools and control panel on the device

Amazon documents a shell entry point to the Fire TV control panel, reachable over ADB:

```
adb shell am start com.amazon.ssm/com.amazon.ssm.ControlPanel
```

and a system dump of CPU, memory and network counters through the same service.
*Verified* — Amazon Developer, Developer Tools Menu (documented for Fire TV devices in general).
*Unknown* — whether these component names exist and behave the same on Fire OS 5.2.7.4. Test on
the device before relying on them; do not assume.

## 4. Serial console and debug UART — not documented here

Community sources mention a debug UART at 1.8 V logic level. Reaching it requires opening the device
and soldering or probing the board. The documentation in this repository does not describe that work.
See the safety rule in the [boot process research](../research/boot-process.md).

## 5. Things that are not channels

- **EDL and fastboot modes.** On the toolkit's tested unit, `adb reboot edl` only returned to normal
  Lab126 USB ADB; no usable fastboot or EDL interface was established. *Reported* — toolkit
  compatibility notes. Do not treat these as available.
- **Temporary root.** Temporary root on the stock system is covered in the
  [stock Fire OS guide](stock-fire-os.md). It is not a communication channel and does not persist
  across updates or reboots. *Reported*.

## Practical rules

- Start with network ADB. Only use USB ADB if the network route is unavailable.
- Keep the device on a known network. Note its IP address before each session. Use a DHCP
  reservation on the router if you need a stable address (router feature, not verified for this device).
- Keep the stock state unchanged while researching. Record any setting you change, and the
  Fire OS version, in the research notes.
- Anything that requires opening the device, or modifying the boot chain, is out of scope for this
  guide and needs the gates in the boot process research first.

## Open questions

- Does network ADB still reconnect reliably after reboot on Fire OS 5.2.7.4?
- Does the `com.amazon.ssm` control-panel entry point exist and respond on this build?
- Is there a supported way to read the device's Fire OS build and kernel version over ADB for the
  research log (`getprop` and `uname -a` are standard Android shell commands; verify on this device)?

## Sources

- Amazon Developer, Connect to Fire TV Through ADB:
  <https://developer.amazon.com/docs/fire-tv/connecting-adb-to-device.html>
- Amazon Developer, Developer Tools Menu (Fire TV):
  <https://www.developer.amazon.com/docs/fire-tv/developer-tools>
- Amazon Developer, Fire OS overview (device models and Fire OS versions):
  <https://developer.amazon.com/docs/fire-tv/fire-os-overview.html>
- AFTVnews, Fire OS 5 developer preview notes (ADB reported as buggy, 2015):
  <https://www.aftvnews.com/fire-os-5-public-software-update-makes-first-appearance/>
- Fire TV Bueller Toolkit README (tested unit, EDL note):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/README.md>
