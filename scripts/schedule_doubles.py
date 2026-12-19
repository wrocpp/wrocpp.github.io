"""Dates that deliberately carry two posts, and when the second one is advertised.

Shared by check-pubdates.py (which enforces the shape) and
auto-schedule-next.py (which acts on the hour), so the plan lives in one place
and the two scripts cannot drift apart.

Background. The site publishes one post a day, and auto-schedule-next.py pushes
every post to Buffer at 08:00Z. A second post sharing a date would therefore be
pushed into the same slot as the first, and one of the two would go out
unadvertised -- which is why check-pubdates.py treats a duplicate pubDate as an
error, and why it has three recorded incidents behind it.

The 08:00Z limit turns out to belong to auto-schedule-next.py, not to Buffer.
push-to-buffer.py accepts an explicit --at. So two posts can share a date as
long as the second is pushed at a different hour, which is what this table
records.

This is NOT a way to silence the duplicate-pubDate gate. Adding a date here is a
publishing decision: it says a second post is planned for that day, names the
slug it will have, and fixes the hour it goes out at. The gate checks that
reality matches, and warns while the planned post is still unwritten.
"""

# date -> {slug of the SECOND post, UTC hour it is pushed at, why}
INTENTIONAL_DOUBLES: dict[str, dict] = {
    # 14 to 18 September 2026 each reserved a second slot for a CppCon daily
    # short. None were written: the posts needed same-day reporting from the
    # conference that never arrived, so five 16:00Z slots went out empty.
    # The entries are removed because the dates have passed and a warning
    # about a date in the past trains you to ignore the gate. A daily-post
    # reservation only works if someone is committed to filing each day.
    # The modules tracker passed 228 projects on 8 September. A reactive short
    # runs alongside the reflection series post instead of waiting for the
    # first open date in November.
    "2026-09-21": {"slug": "modules-tracker-228", "hour": 16,
                   "why": "modules tracker news alongside the reflection series"},
    # The CUDA piece is the technical companion to Neil Talap's article
    # (issue #107). It moves up from 19 October so both go live the same day.
    "2026-09-26": {"slug": "cuda-lock-in-is-not-the-language", "hour": 16,
                   "why": "companion to a guest article publishing the same day"},
    # A reader's LinkedIn comment on enum aliases gets its answer while the
    # thread is still active, beside the cross-language flagship.
    "2026-10-01": {"slug": "enum-aliases", "hour": 16,
                   "why": "reply to a reader comment alongside the flagship"},
    # The Packt C++ book bundle on Humble ends on 12 October, so the short
    # runs now beside the reflection series post rather than after the sale.
    "2026-10-02": {"slug": "humble-cpp-masterclass", "hour": 16,
                   "why": "time-limited book bundle alongside the reflection series"},
    # First episode of the reflect-moc series (Qt meta-objects from C++26
    # reflection). The topic is current now, so it runs beside the evergreen
    # post of the day instead of waiting for the first open date.
    "2026-10-06": {"slug": "qt-metaobject-from-reflection", "hour": 16,
                   "why": "reflect-moc series episode 1 alongside the evergreen post"},
    # EDG's C++ front end was open-sourced on 30 September and Compiler
    # Explorer added reflection builds the same day, so the short runs
    # beside the evergreen post (pmr-allocator-aware) rather than waiting.
    "2026-10-08": {"slug": "edg-front-end-open-source", "hour": 16,
                   "why": "EDG open-source news alongside the evergreen post"},
    # Second episode of the reflect-moc series (why a Qt signal is a data member
    # and what it costs). It runs beside the evergreen post of the day.
    "2026-10-09": {"slug": "qt-signals-as-data-members", "hour": 16,
                   "why": "reflect-moc series episode 2 alongside the evergreen post"},
    # A short on the September mailing's three contracts papers, written while
    # the mailing is current, beside the evergreen ctre-costs post.
    "2026-10-10": {"slug": "dis-ballot-contracts-papers", "hour": 16,
                   "why": "mailing news short alongside the evergreen post"},
    # Third episode of the reflect-moc series (how RQT_OBJECT finds its class and
    # how RQT_PROPERTY parses the Q_PROPERTY text). It runs beside the evergreen
    # post of the day.
    "2026-10-12": {"slug": "qt-object-that-never-names-its-class", "hour": 16,
                   "why": "reflect-moc series episode 3 alongside the evergreen post"},
    # QTBUG-151347 was filed on 12 October: a moved-from std::function is not
    # empty on libc++. Episode 1 of the series runs beside the function_ref post.
    "2026-10-13": {"slug": "moved-from-function", "hour": 16,
                   "why": "QTBUG-151347 news short alongside the function_ref post"},
    # A reactive GCC trunk short on a coroutine promise with both return_value
    # and return_void (P3950R1), beside the evergreen optional-ref post.
    "2026-10-14": {"slug": "coroutine-return-void-and-value", "hour": 16,
                   "why": "GCC trunk coroutine news short alongside the evergreen post"},
    # Fourth episode of the reflect-moc series (signals, slots and thread affinity
    # in the Qt-free core, with the ThreadSanitizer results). It runs beside the
    # evergreen post of the day.
    "2026-10-15": {"slug": "signals-slots-threads-without-qt", "hour": 16,
                   "why": "reflect-moc series episode 4 alongside the evergreen post"},
    # A reactive stdlib short on the std::span initializer_list constructor,
    # beside the evergreen memory-safety post.
    "2026-10-16": {"slug": "span-initializer-list-removed", "hour": 16,
                   "why": "C++26 stdlib news short alongside the evergreen post"},
    # libstdc++ on GCC trunk now rejects a dangling std::pair or std::tuple in
    # every language mode, and two libstdc++ security fixes landed in the same
    # weeks. The short runs beside the evergreen post of the day.
    "2026-10-17": {"slug": "libstdcxx-dangling-pair-tuple", "hour": 16,
                   "why": "libstdc++ trunk and security-fix news alongside the evergreen post"},
    # A library-release short on simdjson 5.0 (reflection officially supported,
    # key selectors, big integers) with a Compiler Explorer demo, beside the
    # evergreen post of the day.
    "2026-10-18": {"slug": "simdjson-5-reflection-supported", "hour": 16,
                   "why": "simdjson 5.0 library news short alongside the evergreen post"},
    # Episode 2 of the QTBUG-151347 series (hand-off patterns) runs beside the
    # Qt examples post of the day.
    "2026-10-19": {"slug": "hand-off-tasks-across-threads", "hour": 16,
                   "why": "QTBUG-151347 series episode 2 alongside the Qt examples post"},
    # The pre-Buzios mailing closes on 23 October, so the calendar short
    # runs beside the evergreen post (reflection-on-released-gcc) on the
    # 20th while a paper author can still act on the date.
    "2026-10-20": {"slug": "dates-to-watch-buzios-gcc17", "hour": 16,
                   "why": "calendar short ahead of the Buzios meeting and GCC 17 stage 3"},
    # An analysis of the meta-objects Qt Bridges' Rust layer builds at run time,
    # replayed in C++ and diffed against moc. It runs beside the evergreen post
    # (gcc-expansion-named-range) on the 21st.
    "2026-10-21": {"slug": "replay-qt-bridges-meta-objects-against-moc", "hour": 16,
                   "why": "Qt Bridges meta-object analysis alongside the evergreen post"},
    # Leonardo Rossi's spec for observable Qt containers, regenerated by two
    # agents. It takes the second slot the Rust and Swift short held, so the
    # discussion with the reader keeps moving; that short moved to 1 November.
    "2026-10-22": {"slug": "regenerate-qt-containers-from-a-spec", "hour": 16,
                   "why": "reply to a reader's spec for observable Qt containers, beside the evergreen post"},
    # Reporting under the EU Cyber Resilience Act has applied since 11 September
    # 2026, and Qt shipped a declaration with 6.12 LTS on 30 September, so the
    # fact-only short runs beside the evergreen portable-simd post.
    "2026-10-23": {"slug": "cra-reporting-live-qt-declaration", "hour": 16,
                   "why": "EU CRA reporting news short alongside the evergreen post"},
    # Episode 3 of the QTBUG-151347 series (what C++23 and C++26 promise) runs
    # beside the derive-eq-hash post of the day.
    "2026-10-24": {"slug": "function-wrappers-after-move", "hour": 16,
                   "why": "QTBUG-151347 series episode 3 alongside the derive-eq-hash post"},
    # P2287R6 now compiles on GCC trunk with -std=c++29. The June Brno post had
    # to comment that example out, so this follow-up runs beside the GoogleTest
    # post of the day.
    "2026-10-25": {"slug": "gcc-17-base-class-designators", "hour": 16,
                   "why": "P2287R6 runs on GCC trunk alongside the GoogleTest post"},
    # Episode 4 of the QTBUG-151347 series (detecting the leftover copy) runs
    # beside the Boost modules post of the day.
    "2026-10-26": {"slug": "detect-the-leftover-copy", "hour": 16,
                   "why": "QTBUG-151347 series episode 4 alongside the Boost modules post"},
    # A reply to a reader's wishlist for contracts that prove things, with the
    # wishlist run on GCC 16.2. It runs beside the Abseil iterator post of the day.
    "2026-10-27": {"slug": "contracts-that-prove-something", "hour": 16,
                   "why": "reply to a reader's contracts wishlist, tested on GCC 16.2, beside the Abseil post"},
    # The follow-up to the Qt class template post: the ten limits it listed, three
    # defects found while closing them, a row index and the multi containers. It
    # runs beside the post of the day.
    "2026-10-28": {"slug": "qt-observable-models-known-limits", "hour": 16,
                   "why": "follow-up to the Qt class template post, the known limits closed, beside the post of the day"},
    # The flagship of the Qt series: which rows of a moc conformance matrix reflection
    # matches, and a class with no macro. It took the second slot of 29 October from
    # the reflection signature lint, which moved to 2 November.
    "2026-10-29": {"slug": "moc-parity-matrix-reflection", "hour": 16,
                   "why": "Qt series flagship beside the first post of the day"},
    # P3533R2 (constexpr virtual inheritance) is accepted by GCC 16 and Clang
    # trunk, with one case that differs. It runs beside the P0963 post of the day.
    "2026-10-30": {"slug": "constexpr-virtual-inheritance", "hour": 16,
                   "why": "P3533R2 on GCC 16 and Clang trunk alongside the P0963 post"},
    # The Qt 6.12 LTS shipped on 30 September, so its post moves up from 22
    # November. It runs beside the Catch2 post of the day.
    "2026-10-31": {"slug": "sort-qrangemodel-rows-in-qt-6-12", "hour": 16,
                   "why": "Qt 6.12 LTS news, moved up from 22 November, alongside the Catch2 post"},
    # A toolchain-news short on how Microsoft, the Rust Foundation and Swift 6.4
    # describe working with C++. It moved from 22 October, where the Leonardo
    # spec post took the second slot, to the first free second slot.
    "2026-11-01": {"slug": "rust-swift-cpp-interop-toolchains", "hour": 16,
                   "why": "Rust and Swift interop news alongside the evergreen post, moved from 22 October"},
    # A GoogleTest news short. It moved from the first slot of 26 October, where the
    # post on the spec author's two corrections took the morning, to the first free second slot.
    # A reflection lint that flags a dangling-view signature GCC 16.2 does not warn about,
    # written in response to Klaus Iglberger's safety article of 18 October. It moved from
    # 29 October, where the Qt flagship took the second slot.
    "2026-11-02": {"slug": "reflection-dangling-signature", "hour": 16,
                   "why": "reflection signature lint, response to Iglberger's safety article, moved from 29 October"},
    "2026-11-03": {"slug": "googletest-live-at-head", "hour": 16,
                   "why": "GoogleTest release news alongside the first tidy-agent episode, moved from 26 October"},
    # The spec author's addendum on a receiver that changes the container notifying it, run in both
    # bindings, with the matrix test it left out. It runs beside the contract_assert post of the day.
    "2026-11-04": {"slug": "spec-addendum-nested-changes", "hour": 16,
                   "why": "the spec addendum on nested changes, queued in both bindings, beside the contract_assert post"},
    "2026-11-05": {"slug": "moc-parity-bindable-constructors-namespaces", "hour": 16,
                   "why": "the three moc matrix rows that closed after the flagship, beside the Boost modules news"},
    # The response to Leonardo Rossi's contracts post, ahead of the November meeting: their migration
    # example under enforce, observe and ignore, and which names in a predicate are const. It runs beside
    # the evergreen struct-layout post.
    "2026-11-14": {"slug": "contracts-check-that-acts", "hour": 16,
                   "why": "response to a reader's contracts post before the Buzios meeting, alongside the evergreen post"},
    # Two libstdc++ security fixes reached master and the 14, 15 and 16 branches on 29 October,
    # and no point release has them. A vector<bool> built from a size within 62 of SIZE_MAX is
    # accepted by GCC 16.2 and rejected by trunk. It runs beside the Boost decimal post of the day.
    "2026-11-09": {"slug": "vector-bool-size-wraps-to-zero", "hour": 16,
                   "why": "libstdc++ CVE-2026-114691 news short, GCC 16.2 against trunk, beside the Boost decimal post"},
    # A flagship on the three profile papers dated 22 October (P3704R1, P4222R3, P4418R0).
    # It runs beside the reflection series post of the day and lands before the Buzios meeting.
    "2026-11-10": {"slug": "what-the-three-profile-papers-say", "hour": 16,
                   "why": "flagship on the three October profile papers, beside the reflection series post, before Buzios"},
    # The initialization profile of P4222R3 run on the two Compiler Explorer builds, with a thread
    # case from outside the papers. It runs beside the reflection series post and lands before Buzios.
    "2026-11-13": {"slug": "init-profile-against-real-code", "hour": 16,
                   "why": "short on the initialization profile run against real code, beside the reflection series post, before Buzios"},
    # The invalidation profile of P4418R0 run on the experimental GCC build, with cases the paper
    # does not show. It runs beside the reflection series post and lands before Buzios.
    "2026-11-15": {"slug": "invalidation-profile-against-real-code", "hour": 16,
                   "why": "short on the invalidation profile run against the paper's examples, beside the reflection series post, before Buzios"},
    # A short on a std::jthread member declared before the data it uses, after Jelle Bakker's
    # case 2 "Timing Is Everything". It takes the second slot of 11 November.
    "2026-11-11": {"slug": "thread-member-declared-before-its-counter", "hour": 16,
                   "why": "the jthread member order short, from Jelle Bakker's ebook case, beside the DI graph post"},
    # What the by-value std::generator enumerate in Alex Dathskovsky's LinkedIn post allocates on GCC
    # and Clang, with the libstdc++, libc++ and MSVC STL support table. It runs beside the post of
    # the day on matching UB cases to checking tools.
    "2026-11-08": {"slug": "generator-enumerate-by-value", "hour": 16,
                   "why": "allocation cost of a by-value std::generator enumerate, beside the UB checking-tool post"},
    # Lead post from the October LinkedIn batch. It rides the live wave and lands in
    # the first open second slot instead of evicting a queued post.
    "2026-11-07": {"slug": "qt-clate-qml-mcp", "hour": 16,
                   "why": "Qt Clate launch (QML + MCP), beside the Abseil iterators post"},
    # A short on accidental copies in a structured-binding range-for and what a copy does and does not
    # protect, after Adam Bienkunski's LinkedIn post of 7 November. It takes the second slot of 10 December.
    # The C++Online 2027 call for speakers closes on Friday 20 November, and the organisers asked
    # community partners to pass the reminder on. It runs today beside the api-contract-guard post,
    # in the 16:00Z slot, so a reader still has two days to submit.
    "2026-11-18": {"slug": "cpponline-2027-call-for-speakers", "hour": 16,
                   "why": "C++Online 2027 call for speakers closes 20 November, beside the api-contract-guard post"},
    # News short on a misplaced [[nodiscard]] that MSVC ignores at /W4, beside
    # the tidy-agent series post of the day.
    "2026-12-02": {"slug": "misplaced-nodiscard-msvc", "hour": 16,
                   "why": "safe-C++ news short beside the tidy-agent series post"},
    "2026-12-10": {"slug": "structured-binding-copies-in-range-for", "hour": 16,
                   "why": "structured-binding copies and reentrancy, from Adam Bienkunski's post, beside the first debugger post"},
    # The Buzios meeting ended on 21 November. Its coverage is four posts on
    # consecutive days, advertised at 16:00Z beside the daily 08:00Z posts.
    "2026-11-22": {"slug": "buzios-2026-trip-report", "hour": 16,
                   "why": "Buzios series post 1, the overview, beside the co-yield post"},
    "2026-11-23": {"slug": "buzios-always-enforced-contract-label", "hour": 16,
                   "why": "Buzios series post 2, beside the Clang lifetime-safety post"},
    "2026-11-24": {"slug": "buzios-cpp26-fixes", "hour": 16,
                   "why": "Buzios series post 3, beside the default-or-braces post"},
    # Series post 4 (buzios-cpp29-papers) goes out at 08:00Z on 25 November, so
    # the entry names the existing post, which is already queued at 16:00Z.
    "2026-11-25": {"slug": "five-spellings-of-a-64-byte-compare", "hour": 16,
                   "why": "queued at 16:00Z before the Buzios series; series post 4 takes 08:00Z"},
    "2026-11-30": {"slug": "pusz-buzios-report-contracts-poll", "hour": 16,
                   "why": "Pusz's Buzios report, in the held roundup slot"},
    "2026-12-01": {"slug": "msvc-stl-hardening-cold-path-14-53", "hour": 16,
                   "why": "MSVC 14.53 hardening news, beside the tidy-agent episode"},
    "2026-12-04": {"slug": "structured-binding-pack-lto-crash", "hour": 16,
                   "why": "GCC LTO bug note, beside the tidy-agent episode"},
    # The December safety roundup, sequel to the 25 May essay, goes out at 16:00Z
    # beside the tidy-agent episode of the day.
    "2026-12-07": {"slug": "cpp-safety-state-of-the-union-december-2026", "hour": 16,
                   "why": "December safety roundup, beside the tidy-agent episode"},
    # CppReflectUI episode 1, the pilot of the series, beside the compiler-flags
    # post of the day.
    "2026-12-14": {"slug": "cppreflectui-screens-the-compiler-checks", "hour": 16,
                   "why": "CppReflectUI series episode 1, beside the compiler-flags post"},
    "2026-12-13": {"slug": "contracts-on-a-microcontroller", "hour": 16,
                   "why": "lvgl26 size finding on contracts, beside the RAII ffmpeg post"},
    "2026-12-16": {"slug": "options-struct-links-every-setter", "hour": 16,
                   "why": "lvgl26 size finding on options structs, beside the constexpr assembler flagship"},
    # The method flagship of the lvgl26 size findings, after the contracts
    # (13 Dec) and options-struct (16 Dec) posts it links.
    "2026-12-20": {"slug": "where-did-my-flash-go", "hour": 16,
                   "why": "size-method flagship, beside the from_chars short"},
    "2026-12-21": {"slug": "cppreflectui-swipe-that-vanished", "hour": 16,
                   "why": "CppReflectUI series episode 2, beside the std::polymorphic short"},
}


def second_post_hour(date: str, slug: str) -> int:
    """UTC hour to advertise `slug` on `date`. 8 unless it is a planned second."""
    entry = INTENTIONAL_DOUBLES.get(date)
    if entry and entry["slug"] == slug:
        return int(entry["hour"])
    return 8
