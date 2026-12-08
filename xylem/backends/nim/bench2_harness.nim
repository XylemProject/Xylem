# bench2 harness: Nim (Tier N, u64 bit sum) [volatile-args+u64sum]. Protocol and policy: xylem/bench2/driver.py.
#
# xylem/bench2/langs.py generates main.nim:
#     const XY_ARITY = n; const XY_NOUT = w
#     include "port.nim"; include "bench2_harness.nim"
#     proc xyCall(a: ptr UncheckedArray[float], o: var array[XY_NOUT, float]) {.inline.} = o[0] = fn(a[0], ...)
#     xyMain()
# built with `nim c -d:release` (as nim_caller).

import std/[strutils, monotimes, times, volatile]

proc xylem_bench_identity(x: float): float = x
proc xylem_bench_light(x: float): float = x + 1.0
proc xylem_bench_heavy(x0: float): float =
  var x = x0
  for _ in 0 ..< 64:
    x = x * 1.0000001 + 0.5
  x

proc xyCall(a: ptr UncheckedArray[float], o: var array[XY_NOUT, float]) {.inline.}

var xySinkCk: uint64
var xyData: seq[float]
var xyN = 0

proc xyBench2(loops: int): (int64, uint64) =
  var acc: uint64 = 0
  var o: array[XY_NOUT, float]
  var base = cast[ptr UncheckedArray[float]](addr xyData[0])
  let t0 = getMonoTime()
  for l in 0 ..< loops:
    let p = volatileLoad(addr base)             # opaque args per pass
    for c in 0 ..< xyN:
      xyCall(cast[ptr UncheckedArray[float]](addr p[c * XY_ARITY]), o)
      for k in 0 ..< XY_NOUT:
        acc = acc + cast[uint64](volatileLoad(addr o[k]))   # escape + IEEE bits; uint64 `+` wraps
  let el = inNanoseconds(getMonoTime() - t0)
  volatileStore(addr xySinkCk, acc)             # once per batch
  (el, acc)

proc xyFmt(v: float): string = formatFloat(v, ffDefault, 17)

proc xyMain() =
  discard xylem_bench_identity(0.0) + xylem_bench_light(0.0) + xylem_bench_heavy(0.0)
  var line: string
  while readLine(stdin, line):
    let f = line.splitWhitespace()
    if f.len == 0: continue
    try:
      case f[0]
      of "quit": return
      of "cases":
        xyN = parseInt(f[1])
        if parseInt(f[2]) != XY_ARITY: raise newException(ValueError, "arity mismatch")
        xyData = newSeq[float](max(1, xyN * XY_ARITY))
        for c in 0 ..< xyN:
          let w = readLine(stdin).splitWhitespace()
          for k in 0 ..< XY_ARITY: xyData[c * XY_ARITY + k] = parseFloat(w[k])
        stdout.write("ok\n")
      of "call":
        var o: array[XY_NOUT, float]
        let c = parseInt(f[1])
        xyCall(cast[ptr UncheckedArray[float]](addr xyData[c * XY_ARITY]), o)
        var parts: seq[string]
        for v in o: parts.add(xyFmt(v))
        stdout.write("ok " & $XY_NOUT & " " & parts.join(" ") & "\n")
      of "bench2":
        let (ns, ck) = xyBench2(parseInt(f[1]))
        stdout.write("ok " & $ns & " " & $ck & "\n")
      else:
        stdout.write("err unknown request\n")
    except CatchableError as e:
      stdout.write("err " & e.msg.replace("\n", " ") & "\n")
    flushFile(stdout)
