# CppReflectUI: a swipe that vanished on a watch, and what LVGL's pointer said

## Body
A quick swipe back on an LVGL watch was sometimes ignored, and the face stayed shifted left.

The cause took one printout of what LVGL knows about the finger. A page that slides lies partly outside the widget that holds the pages. LVGL takes that for content to scroll to, the finger scrolled the holder, and LVGL sends no swipe once a scroll has started. The fix is one line: the holder is not scrollable.

Before that, a day went on three theories (a deleted page, a race, a late lift of the touch chip), and none had a test that failed for the stated reason. The post shows the test that does. It swipes at six moments of the slide and compares a picture of the screen with the face before. A random walk over the moments of change then found a second fault, a page asked back from outside the new transition's range.

The board run is in the post too: three swipes back, each capture byte-identical to the face. The finger came over the console and skips the touch chip, and the run was not repeated on a build without the fix.

CppReflectUI is written by Filip Sajdak, who runs wro.cpp. It is a 0.2.0 preview over LVGL, and the watch example runs on one ESP32-S3 board. MIT, as is LVGL.

https://wrocpp.github.io/posts/cppreflectui-swipe-that-vanished/

## Hashtags
#cpp #cpp26 #lvgl #embedded #testing #debugging #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "A fix without a failing test is a guess" with a subtitle about a swipe that vanished on an LVGL watch, found with one printout of LVGL's pointer and fixed with one line. Citation footer: wro.cpp, 2026-12-21.

## Suggested post time
Monday 2026-12-21, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC std::polymorphic post; episode 2 of the CppReflectUI series.
