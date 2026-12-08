<?php
// bench2 harness: PHP (Tier I, float-sum). Protocol and policy: xylem/bench2/driver.py.
// php bench2_harness.php <port.php | @identity | @light | @heavy> <function> <arity>
// Records opcache.enable_cli / opcache.jit on stderr: if the JIT is on, the JIT warm-up rule applies (v2 §7).

function xylem_bench_identity($x) { return $x; }
function xylem_bench_light($x) { return $x + 1.0; }
function xylem_bench_heavy($x) { for ($k = 0; $k < 64; $k++) { $x = $x * 1.0000001 + 0.5; } return $x; }

$sel = $argv[1];
$name = $argv[2];
if ($sel[0] === '@') {
    $fn = 'xylem_bench_' . substr($sel, 1);
} else {
    require $sel;
    $fn = $name;
}
if (!function_exists($fn)) { fwrite(STDERR, "function not found: $fn\n"); exit(2); }
fwrite(STDERR, 'opcache.enable_cli=' . var_export(ini_get('opcache.enable_cli'), true)
    . ' opcache.jit=' . var_export(ini_get('opcache.jit'), true) . "\n");

function xy_bench2_scalar(callable $fn, array $cases, int $loops): array {
    $acc = 0.0;
    $t0 = hrtime(true);
    for ($l = 0; $l < $loops; $l++) {
        foreach ($cases as $args) { $acc += $fn(...$args); }
    }
    return [hrtime(true) - $t0, $acc];
}

function xy_bench2_multi(callable $fn, array $cases, int $loops): array {
    $acc = 0.0;
    $t0 = hrtime(true);
    for ($l = 0; $l < $loops; $l++) {
        foreach ($cases as $args) { foreach ($fn(...$args) as $x) { $acc += $x; } }
    }
    return [hrtime(true) - $t0, $acc];
}

function xy_fmt($v): string { return sprintf('%.17g', $v); }

$cases = [];
$multi = false;
$in = STDIN;
while (($line = fgets($in)) !== false) {
    $f = preg_split('/\s+/', trim($line));
    if ($f[0] === '') continue;
    try {
        if ($f[0] === 'quit') break;
        if ($f[0] === 'cases') {
            $cases = [];
            for ($c = 0; $c < (int)$f[1]; $c++) {
                $cases[] = array_map('floatval', preg_split('/\s+/', trim(fgets($in))));
            }
            $multi = count($cases) > 0 && is_array($fn(...$cases[0]));
            echo "ok\n";
        } elseif ($f[0] === 'call') {
            $r = $fn(...$cases[(int)$f[1]]);
            $vals = is_array($r) ? array_values($r) : [$r];
            echo 'ok ' . count($vals) . ' ' . implode(' ', array_map('xy_fmt', $vals)) . "\n";
        } elseif ($f[0] === 'bench2') {
            [$ns, $acc] = $multi ? xy_bench2_multi($fn, $cases, (int)$f[1]) : xy_bench2_scalar($fn, $cases, (int)$f[1]);
            echo 'ok ' . $ns . ' ' . xy_fmt($acc) . "\n";
        } else {
            echo "err unknown request\n";
        }
    } catch (Throwable $e) {
        echo 'err ' . str_replace("\n", ' ', $e->getMessage()) . "\n";
    }
    fflush(STDOUT);
}
