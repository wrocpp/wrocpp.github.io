# CppReflectUI 0.2.0, a public preview

## Body
A misspelled value in an embedded UI is a compile error, and the message says the fix.

CppReflectUI 0.2.0 is out as a public preview. It is a C++26 UI framework on LVGL, formerly lvgl26, in the namespace crui. The compiler checks the screen: a width without a unit, an unknown id or a misspelled LVGL value stops the build. Colours and sizes come from standard design-token JSON files.

What it costs, measured on a Cortex-M4 in QEMU against the same screen in plain LVGL C:
- Code: 246,808 bytes against 244,288, which is 1.03% more.
- LVGL heap: 988 bytes for the screen against 964, and 128 for the task against 36.
- Per widget pair with styles, 15% less heap than C with local styles, and 2% less than C with one shared style.

The price is the toolchain. It needs GCC 16.2 or newer, and the compiler does more work: a file that includes only the core header costs cc1plus 9.6 billion instructions (GCC 16, Mac arm64, minimum of 3 runs). It has not run on a real board yet.

MIT licence: no seat fee, no per-device royalty. CppReflectUI is written by Filip Sajdak, who runs this page, with AI assistance.

Release: https://github.com/CppReflectUI/CppReflectUI/releases/tag/v0.2.0
Site: https://cppreflectui.github.io/

## Hashtags
#cpp #cpp26 #embedded #lvgl #reflection #opensource #designtokens

## Alt-text
wro.cpp card on a light paper background with the magnet logo and a small "launch" label. Headline reads "A misspelled UI value is a compile error." Below it: CppReflectUI 0.2.0, formerly lvgl26, is a public preview of a C++26 UI framework on LVGL, and a width without a unit or an unknown id stops the build. Footer: the date 2026-12-15 and an AI-GENERATED label.

## Suggested post time
Tuesday 2026-12-15, 16:00 UTC
Reason: the day after episode 1 of the series, which links the release, in the 16:00 UTC slot that has no other post. 3 Dec passed before the caption was approved.
