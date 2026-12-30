# Clang trunk warns when co_return hands out a view of a local

## Body
A coroutine returns a view of its own string, and the caller reads freed memory. Clang trunk can now report it. Mark the parameter of return_value as captured and turn on -Wlifetime-safety. Clang 23.1 stays silent on this one. Trunk is unreleased.

https://wrocpp.github.io/posts/clang-trunk-co-return-dangling-view/

## Hashtags
#cpp #clang #coroutines #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "One attribute lets Clang see a dangling co_return" with a subtitle about Clang trunk and Clang 23.1. Citation footer: wro.cpp, 2027-01-01.

## Suggested post time
Friday 2027-01-01, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
