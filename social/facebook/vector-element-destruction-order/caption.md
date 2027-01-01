# A vector does not promise a destruction order

## Body
Three objects in a std::vector were destroyed 1, 2, 3 with libstdc++ and MSVC, and 3, 2, 1 with libc++. The C++ draft gives no order. A critical JSON.parse fix in Node.js 26 comes from a V8 change that pops such a vector from the back. Do the same when your cleanup has to nest.

https://wrocpp.github.io/posts/vector-element-destruction-order/

## Hashtags
#cpp #raii #nodejs #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Your vector may destroy guards oldest first" with a subtitle giving the orders 1 2 3 and 3 2 1 by standard library. Citation footer: wro.cpp, 2027-01-06.

## Suggested post time
Wednesday 2027-01-06, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
