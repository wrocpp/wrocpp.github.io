---
template: social/linkedin-post
---

::::post{type=insight theme=dark logo=top-left}

:::insight{citation="wro.cpp -- 2026-12-30"}
# Swap two object files, lose a contract check
One file enforces, one ignores, and both include one inline function. On GCC 16.2 the link order alone decides between an abort and exit 0.
:::

::::
