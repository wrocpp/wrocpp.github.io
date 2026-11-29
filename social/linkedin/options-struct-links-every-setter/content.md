---
template: social/linkedin-post
---

::::post{type=insight theme=dark logo=top-left}

:::insight{citation="wro.cpp -- 2026-12-16"}
# At -Os, one option set links six setters
On ARM GCC 16.2 at -Os, an options struct applied at run time kept every setter in the binary. Naming the member at compile time kept one. In lvgl26 the change was 34,024 B of flash.
:::

::::
