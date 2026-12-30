---
template: social/linkedin-post
---

::::post{type=insight theme=dark logo=top-left}

:::insight{citation="wro.cpp -- 2026-12-31"}
# This int buffer size goes negative at 1.6 GB
4 * ((len + 2) / 3) + 1 is the padded base64 length. In int my warning runs stayed silent; UBSan reported it at run time.
:::

::::
