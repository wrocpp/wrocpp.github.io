# CppReflectUI: a swipe that vanished on a watch, and what LVGL's pointer said

## Body
On an LVGL watch, a quick swipe back was sometimes ignored and the face stayed shifted left.

The reason: LVGL sends no swipe once it has started a scroll, and a page that slides lies partly outside the widget that holds the pages. LVGL took that for content to scroll to. The fix is one line, and the post shows the test that proves it. It swipes at six moments and compares a picture of the screen with the face before.

CppReflectUI is written by Filip Sajdak, who runs wro.cpp. It is a 0.2.0 preview over LVGL. MIT, as is LVGL.

https://wrocpp.github.io/posts/cppreflectui-swipe-that-vanished/

## Hashtags
#cpp #lvgl #embedded #testing #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "A fix without a failing test is a guess" with a subtitle about a swipe that vanished on an LVGL watch, found with one printout of LVGL's pointer and fixed with one line. Citation footer: wro.cpp, 2026-12-21.

## Suggested post time
Monday 2026-12-21, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC std::polymorphic post; episode 2 of the CppReflectUI series.
