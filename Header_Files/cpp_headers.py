"""
GENERATED USING CLAUDE __ FOR LEARNING PURPOSE.
"""

import sys
import difflib

# (name, category, introduced in, use, gives, example)
ROWS = [
    # ================= Input / Output =================
    ("iostream", "Input / Output", "C++98", "Console input and output.",
     "cin, cout, cerr, clog, endl", 'cout << "Hi"; cin >> x;'),
    ("istream", "Input / Output", "C++98", "Input stream class.",
     "istream, get, getline, ignore, peek", "cin.get(c);"),
    ("ostream", "Input / Output", "C++98", "Output stream class.",
     "ostream, put, flush, endl, ends", "cout.put('A');"),
    ("ios", "Input / Output", "C++98", "Base stream classes and format flags.",
     "ios, ios_base, boolalpha, hex, dec, left, right", "cout << boolalpha << true;"),
    ("iosfwd", "Input / Output", "C++98", "Forward declarations of stream types (used inside headers).",
     "istream, ostream, fstream (declarations only)", "// avoids including the full stream headers"),
    ("iomanip", "Input / Output", "C++98", "Format output (decimals, width, padding).",
     "setw, setprecision, fixed, setfill", "cout << fixed << setprecision(2) << 3.14159;"),
    ("fstream", "Input / Output", "C++98", "Read and write files.",
     "ifstream, ofstream, fstream", 'ofstream f("out.txt"); f << "hi";'),
    ("sstream", "Input / Output", "C++98", "Treat strings like streams (parsing, conversion).",
     "stringstream, istringstream, ostringstream", 'stringstream ss("10 20"); ss >> a >> b;'),
    ("streambuf", "Input / Output", "C++98", "Low-level stream buffers.",
     "streambuf, basic_streambuf", "streambuf* b = cout.rdbuf();"),
    ("syncstream", "Input / Output", "C++20", "Thread-safe output streams.",
     "osyncstream", 'osyncstream(cout) << "safe output";'),
    ("spanstream", "Input / Output", "C++23", "Streams over a fixed char buffer.",
     "ispanstream, ospanstream", "char buf[64]; ospanstream os(span<char>(buf));"),
    ("strstream", "Input / Output", "C++98", "Old char-array streams (deprecated, use sstream).",
     "strstream, istrstream, ostrstream", "// avoid in new code"),
    ("cstdio", "Input / Output", "C++98", "C-style input/output.",
     "printf, scanf, fopen, fclose, puts, getchar", 'printf("%d", x);'),
    ("print", "Input / Output", "C++23", "Formatted printing using {} placeholders.",
     "print, println", 'println("x = {}", x);'),
    ("filesystem", "Input / Output", "C++17", "Paths, folders and file operations.",
     "path, exists, create_directory, directory_iterator, remove", 'filesystem::exists("a.txt");'),

    # ================= Strings & Text =================
    ("string", "Strings & Text", "C++98", "The std::string class and its functions.",
     "string, length, substr, find, stoi, to_string, getline", 'string s = "hello"; s.length();'),
    ("string_view", "Strings & Text", "C++17", "Lightweight read-only view of a string.",
     "string_view, substr, size", 'string_view sv = "hello";'),
    ("cstring", "Strings & Text", "C++98", "C-style string (char array) functions.",
     "strlen, strcpy, strcmp, strcat, memset, memcpy", 'strlen("hello");  // 5'),
    ("cctype", "Strings & Text", "C++98", "Character checks and conversions.",
     "isdigit, isalpha, isupper, isspace, toupper, tolower", "toupper('a');  // 'A'"),
    ("cwctype", "Strings & Text", "C++98", "Wide-character checks and conversions.",
     "iswalpha, iswdigit, towupper", "iswalpha(L'a');"),
    ("cwchar", "Strings & Text", "C++98", "Wide-character strings and I/O.",
     "wcslen, wcscpy, wprintf", 'wcslen(L"hi");  // 2'),
    ("cuchar", "Strings & Text", "C++11", "Convert between multibyte and UTF-16/UTF-32.",
     "mbrtoc16, c16rtomb, mbrtoc32", "// low-level Unicode conversion"),
    ("charconv", "Strings & Text", "C++17", "Fast number <-> text conversion.",
     "to_chars, from_chars", "from_chars(s.data(), s.data() + s.size(), n);"),
    ("format", "Strings & Text", "C++20", "Python-style text formatting.",
     "format, format_to, formatter", 'string s = format("{} + {}", 1, 2);'),
    ("regex", "Strings & Text", "C++11", "Regular expressions.",
     "regex, regex_match, regex_search, regex_replace, smatch", 'regex_match("abc", regex("a.c"));'),
    ("locale", "Strings & Text", "C++98", "Language/region specific formatting.",
     "locale, use_facet, imbue", 'cout.imbue(locale(""));'),
    ("clocale", "Strings & Text", "C++98", "C locale functions.",
     "setlocale, localeconv, LC_ALL", 'setlocale(LC_ALL, "");'),
    ("codecvt", "Strings & Text", "C++11", "Text encoding conversions (deprecated since C++17).",
     "codecvt_utf8, wstring_convert", "// deprecated"),

    # ================= Containers =================
    ("array", "Containers", "C++11", "Fixed-size array with helpful member functions.",
     "array, size, at, fill", "array<int, 5> a = {1, 2, 3, 4, 5};"),
    ("vector", "Containers", "C++98", "Dynamic (resizable) array.",
     "vector, push_back, size, pop_back, insert, erase", "vector<int> v = {1, 2, 3}; v.push_back(4);"),
    ("deque", "Containers", "C++98", "Double-ended queue (fast at both ends).",
     "deque, push_front, push_back, pop_front", "deque<int> d; d.push_front(1);"),
    ("list", "Containers", "C++98", "Doubly linked list.",
     "list, push_front, push_back, splice, sort", "list<int> l = {1, 2, 3};"),
    ("forward_list", "Containers", "C++11", "Singly linked list.",
     "forward_list, push_front, insert_after", "forward_list<int> f; f.push_front(1);"),
    ("set", "Containers", "C++98", "Sorted collection of unique elements (also multiset).",
     "set, multiset, insert, find, erase", "set<int> s = {3, 1, 2};  // stored as 1 2 3"),
    ("map", "Containers", "C++98", "Key-value pairs sorted by key (also multimap).",
     "map, multimap, insert, find, count", 'map<string, int> m; m["age"] = 20;'),
    ("unordered_set", "Containers", "C++11", "Hash-based set of unique elements.",
     "unordered_set, insert, count", "unordered_set<int> s = {1, 2};"),
    ("unordered_map", "Containers", "C++11", "Key-value pairs using a hash table (faster lookups).",
     "unordered_map, unordered_multimap", 'unordered_map<string, int> m; m["a"] = 1;'),
    ("queue", "Containers", "C++98", "FIFO queue (first in, first out) and priority queue.",
     "queue, priority_queue, push, pop, front", "queue<int> q; q.push(5);"),
    ("stack", "Containers", "C++98", "LIFO stack (last in, first out).",
     "stack, push, pop, top", "stack<int> st; st.push(5);"),
    ("bitset", "Containers", "C++98", "Fixed-size sequence of bits.",
     "bitset, set, test, count, to_string", "bitset<8> b(5);  // 00000101"),
    ("span", "Containers", "C++20", "Non-owning view over contiguous data.",
     "span, size, subspan", "span<int> sp(v);"),
    ("mdspan", "Containers", "C++23", "Multi-dimensional view over data.",
     "mdspan, extents", "mdspan m(data, 3, 4);"),
    ("flat_map", "Containers", "C++23", "Sorted map stored in contiguous memory.",
     "flat_map, flat_multimap", "flat_map<int, int> m; m[1] = 2;"),
    ("flat_set", "Containers", "C++23", "Sorted set stored in contiguous memory.",
     "flat_set, flat_multiset", "flat_set<int> s = {3, 1, 2};"),

    # ================= Iterators & Ranges =================
    ("iterator", "Iterators & Ranges", "C++98", "Iterator tools.",
     "begin, end, next, prev, advance, distance, back_inserter", "auto it = next(v.begin());"),
    ("ranges", "Iterators & Ranges", "C++20", "Range-based algorithms and lazy views.",
     "ranges::sort, views::filter, views::transform", "ranges::sort(v);"),
    ("generator", "Iterators & Ranges", "C++23", "Coroutine-based generator type.",
     "generator", "generator<int> gen() { co_yield 1; }"),

    # ================= Algorithms =================
    ("algorithm", "Algorithms", "C++98", "Ready-made algorithms for containers.",
     "sort, reverse, find, min, max, swap, binary_search, count", "sort(v.begin(), v.end());"),
    ("numeric", "Algorithms", "C++98", "Numeric algorithms.",
     "accumulate, iota, gcd, lcm, partial_sum", "accumulate(v.begin(), v.end(), 0);  // sum"),
    ("execution", "Algorithms", "C++17", "Parallel execution policies for algorithms.",
     "execution::seq, execution::par", "sort(execution::par, v.begin(), v.end());"),

    # ================= Math & Numerics =================
    ("cmath", "Math & Numerics", "C++98", "Mathematical functions.",
     "sqrt, pow, sin, cos, tan, abs, floor, ceil, log, round", "double r = sqrt(25);  // 5"),
    ("complex", "Math & Numerics", "C++98", "Complex numbers.",
     "complex, real, imag, abs, arg", "complex<double> z(1, 2);"),
    ("valarray", "Math & Numerics", "C++98", "Arrays optimized for math operations.",
     "valarray, sum, apply", "valarray<int> v = {1, 2, 3};"),
    ("random", "Math & Numerics", "C++11", "Modern, better random number generation.",
     "mt19937, uniform_int_distribution, random_device", "mt19937 gen(random_device{}());"),
    ("numbers", "Math & Numerics", "C++20", "Math constants.",
     "numbers::pi, numbers::e, numbers::sqrt2", "double p = numbers::pi;"),
    ("cfenv", "Math & Numerics", "C++11", "Floating-point environment control.",
     "fesetround, feclearexcept, FE_UPWARD", "fesetround(FE_UPWARD);"),
    ("ratio", "Math & Numerics", "C++11", "Compile-time rational numbers.",
     "ratio, milli, kilo", "ratio<1, 3> r;"),
    ("bit", "Math & Numerics", "C++20", "Bit manipulation.",
     "popcount, rotl, rotr, bit_ceil, has_single_bit", "popcount(7u);  // 3"),
    ("stdfloat", "Math & Numerics", "C++23", "Fixed-width floating-point types.",
     "float16_t, float32_t, float64_t, bfloat16_t", "float32_t x = 1.0f32;"),
    ("climits", "Math & Numerics", "C++98", "Integer type limits (C-style).",
     "INT_MAX, INT_MIN, LONG_MAX, CHAR_BIT", "int m = INT_MAX;"),
    ("cfloat", "Math & Numerics", "C++98", "Floating-point type limits (C-style).",
     "FLT_MAX, DBL_MAX, DBL_EPSILON", "double e = DBL_EPSILON;"),
    ("limits", "Math & Numerics", "C++98", "Min/max values of data types (C++ style).",
     "numeric_limits", "numeric_limits<int>::max();"),
    ("cstdint", "Math & Numerics", "C++11", "Fixed-width integer types.",
     "int8_t, int32_t, uint64_t, INT32_MAX", "uint8_t b = 255;"),
    ("cinttypes", "Math & Numerics", "C++11", "Integer format macros and conversions.",
     "PRId64, strtoimax, imaxabs", 'printf("%" PRId64, x);'),

    # ================= Utilities =================
    ("cstdlib", "Utilities", "C++98", "General utilities: random numbers, conversions, exit.",
     "rand, srand, exit, abs, atoi, malloc, system", "int n = rand() % 100 + 1;"),
    ("ctime", "Utilities", "C++98", "Date and time functions (C-style).",
     "time, clock, difftime, localtime", "srand(time(0));"),
    ("chrono", "Utilities", "C++11", "High-precision time and durations (timing code).",
     "steady_clock, duration, milliseconds, system_clock", "auto t = chrono::steady_clock::now();"),
    ("utility", "Utilities", "C++98", "Pair and move/swap helpers.",
     "pair, move, swap, forward, make_pair", 'pair<int, string> p = {1, "a"};'),
    ("tuple", "Utilities", "C++11", "Fixed-size group of different types.",
     "tuple, make_tuple, get, tie", "auto t = make_tuple(1, 2.5, 'a');"),
    ("optional", "Utilities", "C++17", "A value that may or may not exist.",
     "optional, nullopt, has_value, value_or", "optional<int> o = 5;"),
    ("variant", "Utilities", "C++17", "Type-safe union (one of several types).",
     "variant, get, holds_alternative, visit", "variant<int, string> v = 5;"),
    ("any", "Utilities", "C++17", "Holds a value of any type.",
     "any, any_cast, has_value", "any a = 5; any_cast<int>(a);"),
    ("expected", "Utilities", "C++23", "Either a value or an error.",
     "expected, unexpected, has_value", "expected<int, string> r = 5;"),
    ("functional", "Utilities", "C++98", "Function objects and wrappers.",
     "function, greater, less, bind, plus", "sort(v.begin(), v.end(), greater<int>());"),
    ("initializer_list", "Utilities", "C++11", "Support for {1, 2, 3} style initialization.",
     "initializer_list", "void f(initializer_list<int> l);"),
    ("cstddef", "Utilities", "C++98", "Basic types and macros.",
     "size_t, nullptr_t, ptrdiff_t, byte", "size_t n = sizeof(int);"),
    ("compare", "Utilities", "C++20", "Three-way comparison (<=>).",
     "strong_ordering, weak_ordering, partial_ordering", "auto r = 1 <=> 2;"),
    ("source_location", "Utilities", "C++20", "Current file / line / function info.",
     "source_location", "source_location::current().line();"),
    ("version", "Utilities", "C++20", "Library version and feature-test macros.",
     "__cpp_lib_* macros", "#if __cpp_lib_ranges"),
    ("cstdarg", "Utilities", "C++98", "Variadic functions (the ... syntax).",
     "va_list, va_start, va_arg, va_end", "void f(int n, ...);"),
    ("csetjmp", "Utilities", "C++98", "Non-local jumps (rarely used, prefer exceptions).",
     "setjmp, longjmp, jmp_buf", "// rarely needed"),
    ("csignal", "Utilities", "C++98", "OS signal handling.",
     "signal, raise, SIGINT", "signal(SIGINT, handler);"),
    ("coroutine", "Utilities", "C++20", "Coroutine support.",
     "coroutine_handle, suspend_always, suspend_never", "// used with co_await / co_yield"),

    # ================= Memory & Types =================
    ("memory", "Memory & Types", "C++98", "Smart pointers and memory utilities.",
     "unique_ptr, shared_ptr, weak_ptr, make_unique, make_shared", "auto p = make_unique<int>(10);"),
    ("memory_resource", "Memory & Types", "C++17", "Pluggable memory allocators (pmr).",
     "pmr::memory_resource, pmr::vector", "pmr::vector<int> v;"),
    ("scoped_allocator", "Memory & Types", "C++11", "Allocator propagation in nested containers.",
     "scoped_allocator_adaptor", "// advanced allocator use"),
    ("new", "Memory & Types", "C++98", "Dynamic memory operators.",
     "new, nothrow, bad_alloc", "int* p = new (nothrow) int[100];"),
    ("type_traits", "Memory & Types", "C++11", "Compile-time type inspection.",
     "is_integral, is_same, enable_if, remove_reference", "is_integral<int>::value;"),
    ("typeinfo", "Memory & Types", "C++98", "Runtime type information.",
     "type_info, typeid, bad_cast", "typeid(x).name();"),
    ("typeindex", "Memory & Types", "C++11", "Wraps type_info so it can be a map key.",
     "type_index", "type_index t(typeid(int));"),
    ("concepts", "Memory & Types", "C++20", "Constraints for templates.",
     "integral, floating_point, same_as, convertible_to", "template<integral T> T f(T x);"),

    # ================= Errors & Debugging =================
    ("cassert", "Errors & Debugging", "C++98", "Runtime checks while debugging.",
     "assert", "assert(x > 0);"),
    ("cerrno", "Errors & Debugging", "C++98", "C-style error codes.",
     "errno, ENOENT, EINVAL", "if (errno == ENOENT) { }"),
    ("exception", "Errors & Debugging", "C++98", "Base exception class and handling tools.",
     "exception, terminate, current_exception", "catch (const exception& e) { cout << e.what(); }"),
    ("stdexcept", "Errors & Debugging", "C++98", "Standard exception classes.",
     "runtime_error, invalid_argument, out_of_range, logic_error", 'throw runtime_error("Oops");'),
    ("system_error", "Errors & Debugging", "C++11", "OS / platform error codes.",
     "error_code, system_error, errc", "error_code ec;"),
    ("stacktrace", "Errors & Debugging", "C++23", "Capture the call stack.",
     "stacktrace", "cout << stacktrace::current();"),

    # ================= Concurrency =================
    ("thread", "Concurrency", "C++11", "Multi-threading.",
     "thread, jthread, this_thread::sleep_for", "thread t(myFunc); t.join();"),
    ("mutex", "Concurrency", "C++11", "Locks to protect shared data.",
     "mutex, lock_guard, unique_lock, scoped_lock", "lock_guard<mutex> g(m);"),
    ("shared_mutex", "Concurrency", "C++14", "Reader/writer locks.",
     "shared_mutex, shared_lock", "shared_lock<shared_mutex> l(m);"),
    ("condition_variable", "Concurrency", "C++11", "Make threads wait and get notified.",
     "condition_variable, wait, notify_one, notify_all", "cv.wait(lock, ready);"),
    ("future", "Concurrency", "C++11", "Asynchronous results.",
     "async, future, promise, packaged_task", "auto f = async(work);"),
    ("atomic", "Concurrency", "C++11", "Lock-free atomic variables.",
     "atomic, fetch_add, load, store", "atomic<int> c{0}; c++;"),
    ("semaphore", "Concurrency", "C++20", "Counting semaphores.",
     "counting_semaphore, binary_semaphore", "binary_semaphore s(1);"),
    ("latch", "Concurrency", "C++20", "One-shot countdown synchronization.",
     "latch, count_down, wait", "latch l(3);"),
    ("barrier", "Concurrency", "C++20", "Reusable thread synchronization point.",
     "barrier, arrive_and_wait", "barrier b(3);"),
    ("stop_token", "Concurrency", "C++20", "Cooperative thread cancellation.",
     "stop_token, stop_source, stop_callback", "stop_source ss;"),

    # ================= Non-standard / Platform =================
    ("bits/stdc++.h", "Non-standard", "GCC only", "Includes almost the whole standard library at once. "
     "Popular in competitive programming, not portable.",
     "everything", "#include <bits/stdc++.h>"),
    ("unistd.h", "Non-standard", "POSIX", "Linux/Unix system calls.",
     "sleep, usleep, fork, getcwd, read, write", "sleep(1);  // wait 1 second"),
    ("windows.h", "Non-standard", "Windows", "Windows API.",
     "Sleep, MessageBox, GetTickCount, system calls", "Sleep(1000);  // wait 1 second"),
    ("conio.h", "Non-standard", "Old DOS/Windows", "Old Turbo C++ console functions.",
     "getch, kbhit, clrscr", "getch();  // not available on Linux"),
]

CATEGORY_ORDER = [
    "Input / Output", "Strings & Text", "Containers", "Iterators & Ranges",
    "Algorithms", "Math & Numerics", "Utilities", "Memory & Types",
    "Errors & Debugging", "Concurrency", "Non-standard",
]

HEADERS = {
    name: {"category": cat, "since": ver, "use": use, "gives": gives, "example": ex}
    for name, cat, ver, use, gives, ex in ROWS
}

# Old C-style names -> C++ names
C_ALIASES = {
    "stdio.h": "cstdio", "math.h": "cmath", "stdlib.h": "cstdlib",
    "string.h": "cstring", "time.h": "ctime", "ctype.h": "cctype",
    "limits.h": "climits", "float.h": "cfloat", "stdint.h": "cstdint",
    "assert.h": "cassert", "errno.h": "cerrno", "signal.h": "csignal",
    "stdarg.h": "cstdarg", "stddef.h": "cstddef", "setjmp.h": "csetjmp",
    "locale.h": "clocale", "wchar.h": "cwchar", "wctype.h": "cwctype",
    "inttypes.h": "cinttypes", "fenv.h": "cfenv",
}


def show(name: str) -> None:
    if name in C_ALIASES:
        print(f"\n  '{name}' is the old C header. In C++ use <{C_ALIASES[name]}>.")
        name = C_ALIASES[name]

    info = HEADERS.get(name)
    if not info:
        print(f"\n  '{name}' not found.")
        close = difflib.get_close_matches(name, HEADERS.keys(), n=3)
        if close:
            print(f"  Did you mean: {', '.join(close)}?")
        print("  Type 'list' to see all headers.\n")
        return

    print(f"\n  #include <{name}>")
    print(f"  {'-' * 56}")
    print(f"  Category : {info['category']}")
    print(f"  Since    : {info['since']}")
    print(f"  Use      : {info['use']}")
    print(f"  Gives    : {info['gives']}")
    print(f"  Example  : {info['example']}\n")


def list_all(names=None) -> None:
    names = list(HEADERS) if names is None else list(names)
    if not names:
        print("\n  Nothing found.\n")
        return
    order = {c: i for i, c in enumerate(CATEGORY_ORDER)}
    names.sort(key=lambda n: (order.get(HEADERS[n]["category"], 99), n))

    current = None
    for n in names:
        info = HEADERS[n]
        if info["category"] != current:
            current = info["category"]
            print(f"\n  [{current}]")
        print(f"    <{n:<20}> {info['since']:<9} {info['use']}")
    print(f"\n  ({len(names)} headers)\n")


def show_everything() -> None:
    for name in sorted(HEADERS):
        show(name)


def search(keyword: str) -> None:
    keyword = keyword.lower()
    hits = [
        n for n, i in HEADERS.items()
        if keyword in n.lower()
        or keyword in i["use"].lower()
        or keyword in i["gives"].lower()
        or keyword in i["category"].lower()
    ]
    if not hits:
        print(f"\n  Nothing found for '{keyword}'.\n")
        return
    list_all(hits)


def by_category(word: str) -> None:
    word = word.lower()
    hits = [n for n, i in HEADERS.items() if word in i["category"].lower()]
    list_all(hits)


def by_standard(arg: str) -> None:
    ver = "C++" + arg.lower().replace("c++", "").strip()
    hits = [n for n, i in HEADERS.items() if i["since"] == ver]
    if not hits:
        print(f"\n  No headers listed for {ver}. Try 98, 11, 14, 17, 20 or 23.\n")
        return
    print(f"\n  Headers introduced in {ver}:")
    list_all(hits)


def show_count() -> None:
    print(f"\n  Total headers in this script: {len(HEADERS)}")
    for cat in CATEGORY_ORDER:
        n = sum(1 for i in HEADERS.values() if i["category"] == cat)
        print(f"    {cat:<20} {n}")
    print()


def menu() -> None:
    print("\n  === C++ Header Files Cheat Sheet ===")
    print("  Commands:")
    print("    list            show all headers by category")
    print("    <name>          look up a header       (e.g. iostream)")
    print("    find <word>     search by keyword      (e.g. find random)")
    print("    cat <word>      headers in a category  (e.g. cat container)")
    print("    std <number>    headers by C++ version (e.g. std 20)")
    print("    all             full details of every header")
    print("    count           how many headers per category")
    print("    quit            exit\n")

    while True:
        try:
            cmd = input("  > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        cmd = cmd.replace("#include", "").replace("<", "").replace(">", "").strip()

        if cmd in ("quit", "exit", "q"):
            break
        elif cmd == "list":
            list_all()
        elif cmd == "all":
            show_everything()
        elif cmd == "count":
            show_count()
        elif cmd.startswith("find "):
            search(cmd[5:])
        elif cmd.startswith("cat "):
            by_category(cmd[4:])
        elif cmd.startswith("std "):
            by_standard(cmd[4:])
        elif cmd:
            show(cmd)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        rest = " ".join(sys.argv[2:]).lower()
        if arg == "--all":
            show_everything()
        elif arg == "--list":
            list_all()
        elif arg == "--count":
            show_count()
        elif arg == "--find" and rest:
            search(rest)
        elif arg == "--cat" and rest:
            by_category(rest)
        elif arg == "--std" and rest:
            by_standard(rest)
        else:
            show(arg.replace("<", "").replace(">", ""))
    else:
        menu()
