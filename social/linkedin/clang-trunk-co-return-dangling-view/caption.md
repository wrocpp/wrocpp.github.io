# Clang trunk warns when co_return hands out a view of a local

## Body
A coroutine builds a string, returns a string_view of it, and the caller reads freed memory. A change merged into Clang on 18 December reports that line at compile time.

It needs two things. The promise marks the parameter of return_value with [[clang::lifetime_capture_by_this]], and the build passes -Wlifetime-safety. With both, Clang trunk warns on a returned local, on a by-value parameter and on a temporary. Without the attribute it says nothing about the local. Clang 23.1 is silent on the local even with both.

One trap: put the attribute on a const T& parameter in a promise that copies, and trunk warns on correct code, even for an int.

Trunk is unreleased, so this can still change.

https://wrocpp.github.io/posts/clang-trunk-co-return-dangling-view/

## Hashtags
#cpp #clang #coroutines #lifetime #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "One attribute lets Clang see a dangling co_return" with a subtitle about the attribute, the lifetime safety flag, Clang trunk and Clang 23.1. Citation footer: wro.cpp, 2027-01-01.

## Suggested post time
Friday 2027-01-01, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
