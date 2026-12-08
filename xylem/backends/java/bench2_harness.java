// bench2 harness: Java (Tier N, u64 bit sum) [local-acc+volatile-end+u64sum]. Protocol and policy: xylem/bench2/driver.py.
//
// xylem/bench2/langs.py compiles this file (as Bench2Harness.java), the port class, and a generated
//     final class XyGlue { static final int ARITY = n, NOUT = w;
//                          static void call(double[] d, int at, double[] o) { o[0] = Port.fn(d[at + 0], ...); } }
// The glue call is static, so HotSpot binds and inlines it. No JMH (new dependency); no per-call volatile store
// (v1's StoreLoad fence per call inflated JVM times): one volatile write per batch.
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

class Bench2Harness {
    static double xylem_bench_identity(double x) { return x; }
    static double xylem_bench_light(double x) { return x + 1.0; }
    static double xylem_bench_heavy(double x) {
        for (int k = 0; k < 64; k++) x = x * 1.0000001 + 0.5;
        return x;
    }

    static volatile long sinkCk;
    static volatile Object opaqueBox;

    @SuppressWarnings("unchecked")
    static <T> T opaque(T x) { opaqueBox = x; return (T) opaqueBox; }

    // Separate method, called once per batch, so HotSpot compiles it normally (not only via OSR).
    static long bench2(double[] data, int n, int loops, long[] ckOut) {
        long acc = 0;
        final double[] o = new double[XyGlue.NOUT];
        long t0 = System.nanoTime();
        for (int l = 0; l < loops; l++) {
            double[] d = opaque(data);                        // opaque args per pass
            for (int c = 0, at = 0; c < n; c++, at += XyGlue.ARITY) {
                XyGlue.call(d, at, o);
                for (int k = 0; k < XyGlue.NOUT; k++) acc += Double.doubleToRawLongBits(o[k]);   // long add wraps
            }
        }
        long el = System.nanoTime() - t0;
        sinkCk = acc;                                         // once per batch
        ckOut[0] = acc;
        return el;
    }

    public static void main(String[] args) throws Exception {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        PrintStream out = new PrintStream(System.out, false, "UTF-8");
        double[] data = new double[1];
        int n = 0;
        long[] ck = new long[1];
        String line;
        while ((line = in.readLine()) != null) {
            String[] f = line.trim().split("\\s+");
            if (f[0].isEmpty()) continue;
            try {
                switch (f[0]) {
                    case "quit":
                        out.flush();
                        return;
                    case "cases": {
                        n = Integer.parseInt(f[1]);
                        if (Integer.parseInt(f[2]) != XyGlue.ARITY) throw new IllegalArgumentException("arity mismatch");
                        data = new double[Math.max(1, n * XyGlue.ARITY)];
                        for (int c = 0; c < n; c++) {
                            String[] w = in.readLine().trim().split("\\s+");
                            for (int k = 0; k < XyGlue.ARITY; k++) data[c * XyGlue.ARITY + k] = Double.parseDouble(w[k]);
                        }
                        out.print("ok\n");
                        break;
                    }
                    case "call": {
                        double[] o = new double[XyGlue.NOUT];
                        XyGlue.call(data, Integer.parseInt(f[1]) * XyGlue.ARITY, o);
                        StringBuilder sb = new StringBuilder("ok ").append(XyGlue.NOUT);
                        for (double v : o) sb.append(' ').append(Double.toString(v));
                        out.print(sb.append('\n'));
                        break;
                    }
                    case "bench2": {
                        long ns = bench2(data, n, Integer.parseInt(f[1]), ck);
                        out.print("ok " + ns + " " + Long.toUnsignedString(ck[0]) + "\n");
                        break;
                    }
                    default:
                        out.print("err unknown request\n");
                }
            } catch (Exception e) {
                out.print("err " + String.valueOf(e).replace('\n', ' ') + "\n");
            }
            out.flush();
        }
    }
}
