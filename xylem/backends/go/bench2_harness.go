// bench2 harness: Go (Tier N, u64 bit sum) [pkg-sink+noinline-opaque+u64sum]. Protocol and policy: xylem/bench2/driver.py.
//
// xylem/bench2/langs.py builds package main from: the port (package line rewritten to main, as go_caller does), this
// file, and a generated glue.go:
//     const xyArity = n; const xyNout = w
//     func xyCall(d []float64, at int, o []float64) { o[0] = fn(d[at+0], ...) }
// Not runtime.KeepAlive (finalizer reachability, not a DCE guarantee): package-level sink + checksum.
package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"
	"time"
)

func xylem_bench_identity(x float64) float64 { return x }
func xylem_bench_light(x float64) float64    { return x + 1.0 }
func xylem_bench_heavy(x float64) float64 {
	for k := 0; k < 64; k++ {
		x = x*1.0000001 + 0.5
	}
	return x
}

var xySinkCk uint64

//go:noinline
func xyOpaque(d []float64) []float64 { return d }

func xyBench2(data []float64, n, loops int) (int64, uint64) {
	var acc uint64
	o := make([]float64, xyNout)
	t0 := time.Now()
	for l := 0; l < loops; l++ {
		d := xyOpaque(data) // opaque args per pass
		for c, at := 0, 0; c < n; c, at = c+1, at+xyArity {
			xyCall(d, at, o)
			for k := 0; k < xyNout; k++ {
				acc += math.Float64bits(o[k])
			}
		}
	}
	el := time.Since(t0).Nanoseconds()
	xySinkCk = acc // package-level store: never eliminated
	return el, acc
}

func main() {
	_ = xylem_bench_identity(0) + xylem_bench_light(0) + xylem_bench_heavy(0)
	in := bufio.NewReaderSize(os.Stdin, 1<<16)
	out := bufio.NewWriter(os.Stdout)
	var data []float64
	n := 0
	readLine := func() (string, bool) {
		s, err := in.ReadString('\n')
		if err != nil && s == "" {
			return "", false
		}
		return strings.TrimRight(s, "\r\n"), true
	}
	for {
		line, ok := readLine()
		if !ok {
			return
		}
		f := strings.Fields(line)
		if len(f) == 0 {
			continue
		}
		func() {
			defer func() {
				if r := recover(); r != nil {
					fmt.Fprintf(out, "err %v\n", r)
				}
			}()
			switch f[0] {
			case "quit":
				out.Flush()
				os.Exit(0)
			case "cases":
				n, _ = strconv.Atoi(f[1])
				data = make([]float64, n*xyArity+1)
				for c := 0; c < n; c++ {
					l, _ := readLine()
					w := strings.Fields(l)
					for k := 0; k < xyArity; k++ {
						data[c*xyArity+k], _ = strconv.ParseFloat(w[k], 64)
					}
				}
				fmt.Fprint(out, "ok\n")
			case "call":
				c, _ := strconv.Atoi(f[1])
				o := make([]float64, xyNout)
				xyCall(data, c*xyArity, o)
				parts := make([]string, xyNout)
				for k, v := range o {
					parts[k] = strconv.FormatFloat(v, 'g', -1, 64)
				}
				fmt.Fprintf(out, "ok %d %s\n", xyNout, strings.Join(parts, " "))
			case "bench2":
				loops, _ := strconv.Atoi(f[1])
				ns, ck := xyBench2(data, n, loops)
				fmt.Fprintf(out, "ok %d %d\n", ns, ck)
			default:
				fmt.Fprint(out, "err unknown request\n")
			}
		}()
		out.Flush()
	}
}
