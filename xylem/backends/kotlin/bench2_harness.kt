// bench2 harness: Kotlin/JVM (Tier N, u64 bit sum) [local-acc+volatile-end+u64sum]. Protocol: xylem/bench2/driver.py.
//
// xylem/bench2/langs.py compiles this file, the port and a generated glue.kt with kotlinc (-include-runtime):
//     const val XY_ARITY = n; const val XY_NOUT = w
//     inline fun xyCall(d: DoubleArray, at: Int, o: DoubleArray) { o[0] = fn(d[at + 0], ...) }
// Runs on HotSpot (same JIT as Java), so it gets the JIT warm-up rule.
@file:JvmName("Bench2Harness")

import java.io.BufferedReader
import java.io.InputStreamReader

fun xylem_bench_identity(x: Double): Double = x
fun xylem_bench_light(x: Double): Double = x + 1.0
fun xylem_bench_heavy(x0: Double): Double {
    var x = x0
    for (k in 0 until 64) x = x * 1.0000001 + 0.5
    return x
}

@Volatile var xySinkCk: Long = 0
@Volatile var xyOpaqueBox: Any? = null

@Suppress("UNCHECKED_CAST")
fun <T> xyOpaque(x: T): T { xyOpaqueBox = x; return xyOpaqueBox as T }

fun xyBench2(data: DoubleArray, n: Int, loops: Int, ckOut: LongArray): Long {
    var acc = 0L
    val o = DoubleArray(XY_NOUT)
    val t0 = System.nanoTime()
    for (l in 0 until loops) {
        val d = xyOpaque(data)                                 // opaque args per pass
        var at = 0
        for (c in 0 until n) {
            xyCall(d, at, o)
            for (k in 0 until XY_NOUT) acc += java.lang.Double.doubleToRawLongBits(o[k])   // wraps
            at += XY_ARITY
        }
    }
    val el = System.nanoTime() - t0
    xySinkCk = acc                                             // once per batch
    ckOut[0] = acc
    return el
}

fun main() {
    val input = BufferedReader(InputStreamReader(System.`in`, Charsets.UTF_8))
    val out = StringBuilder()
    var data = DoubleArray(1)
    var n = 0
    val ck = LongArray(1)
    while (true) {
        val line = input.readLine() ?: break
        val f = line.trim().split(Regex("\\s+"))
        if (f[0].isEmpty()) continue
        out.setLength(0)
        try {
            when (f[0]) {
                "quit" -> return
                "cases" -> {
                    n = f[1].toInt()
                    require(f[2].toInt() == XY_ARITY) { "arity mismatch" }
                    data = DoubleArray(maxOf(1, n * XY_ARITY))
                    for (c in 0 until n) {
                        val w = input.readLine().trim().split(Regex("\\s+"))
                        for (k in 0 until XY_ARITY) data[c * XY_ARITY + k] = w[k].toDouble()
                    }
                    out.append("ok\n")
                }
                "call" -> {
                    val o = DoubleArray(XY_NOUT)
                    xyCall(data, f[1].toInt() * XY_ARITY, o)
                    out.append("ok ").append(XY_NOUT)
                    for (v in o) out.append(' ').append(v.toString())
                    out.append('\n')
                }
                "bench2" -> {
                    val ns = xyBench2(data, n, f[1].toInt(), ck)
                    out.append("ok ").append(ns).append(' ').append(java.lang.Long.toUnsignedString(ck[0])).append('\n')
                }
                else -> out.append("err unknown request\n")
            }
        } catch (e: Exception) {
            out.setLength(0)
            out.append("err ").append(e.toString().replace('\n', ' ')).append('\n')
        }
        print(out)
        System.out.flush()
    }
}
