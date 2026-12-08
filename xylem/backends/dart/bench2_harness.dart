// bench2 harness: Dart VM, JIT via `dart run` (Tier N, u64 bit sum) [never-inline-opaque+toplevel-end+u64sum].
// Protocol and policy: xylem/bench2/driver.py.
//
// xylem/bench2/langs.py writes xy_glue.dart next to this file (circular imports are fine in Dart):
//     import 'port.dart';
//     const int xyArity = n; const int xyNout = w;
//     @pragma('vm:prefer-inline') void xyCall(Float64List d, int at, Float64List o) { o[0] = fn(d[at + 0], ...); }
// and runs this file with the Dart VM. The call is a static top-level call the JIT can inline (a closure parameter
// measured ~11 ns of call overhead and failed the canary).
import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'xy_glue.dart';

double xylem_bench_identity(double x) => x;
double xylem_bench_light(double x) => x + 1.0;
double xylem_bench_heavy(double x) {
  for (var k = 0; k < 64; k++) {
    x = x * 1.0000001 + 0.5;
  }
  return x;
}

int xyCk = 0; // top-level sink, written once per batch

@pragma('vm:never-inline')
Float64List xyOpaque(Float64List a) => a;

final Float64List _xyF = Float64List(1);
final Int64List _xyI = Int64List.view(_xyF.buffer); // same 8 bytes: IEEE-754 bits as a signed 64-bit int

List<int> xyBench2(Float64List data, int n, int loops) {
  const arity = xyArity, nout = xyNout;
  var acc = 0;
  final o = Float64List(nout);
  final sw = Stopwatch()..start();
  for (var l = 0; l < loops; l++) {
    final d = xyOpaque(data); // opaque args per pass
    for (var c = 0, at = 0; c < n; c++, at += arity) {
      xyCall(d, at, o);
      for (var k = 0; k < nout; k++) {
        _xyF[0] = o[k];
        acc = acc + _xyI[0]; // Dart VM ints are 64-bit and wrap
      }
    }
  }
  final ns = sw.elapsedTicks * 1000000000 ~/ sw.frequency;
  xyCk = acc;
  return [ns, acc];
}

Future<void> main() async {
  const arity = xyArity, nout = xyNout;
  final lines = StreamIterator(stdin.transform(utf8.decoder).transform(const LineSplitter()));
  var data = Float64List(1);
  var n = 0;
  while (await lines.moveNext()) {
    final f = lines.current.trim().split(RegExp(r'\s+'));
    if (f[0].isEmpty) continue;
    String reply;
    try {
      switch (f[0]) {
        case 'quit':
          await stdout.flush();
          exit(0);
        case 'cases':
          n = int.parse(f[1]);
          if (int.parse(f[2]) != arity) throw ArgumentError('arity mismatch');
          data = Float64List(n * arity > 0 ? n * arity : 1);
          for (var c = 0; c < n; c++) {
            if (!await lines.moveNext()) throw StateError('cases ended early');
            final w = lines.current.trim().split(RegExp(r'\s+'));
            for (var k = 0; k < arity; k++) {
              data[c * arity + k] = double.parse(w[k]);
            }
          }
          reply = 'ok';
          break;
        case 'call':
          final o = Float64List(nout);
          xyCall(data, int.parse(f[1]) * arity, o);
          reply = 'ok $nout ${o.map((v) => v.toString()).join(' ')}';
          break;
        case 'bench2':
          final r = xyBench2(data, n, int.parse(f[1]));
          reply = 'ok ${r[0]} ${r[1]}';
          break;
        default:
          reply = 'err unknown request';
      }
    } catch (e) {
      reply = 'err ${e.toString().replaceAll('\n', ' ')}';
    }
    stdout.write('$reply\n');
    await stdout.flush();
  }
}
