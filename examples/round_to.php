<?php
// xylem:job xylem:math.round_to
// xylem:function round_to_php

// Python a // b: floored int division for two ints; CPython's float algorithm otherwise.
function round_to_php_floordiv($a, $b)
{
    if (is_int($a) && is_int($b)) {
        $q = intdiv($a, $b);
        if (($a % $b) != 0 && (($a < 0) !== ($b < 0))) {
            $q -= 1;
        }
        return $q;
    }
    $x = (float)$a;
    $y = (float)$b;
    $mod = fmod($x, $y);
    $div = ($x - $mod) / $y;
    if ($mod != 0 && (($y < 0) !== ($mod < 0))) {
        $div -= 1.0;
    }
    if ($div != 0) {
        $fl = floor($div);
        if ($div - $fl > 0.5) {
            $fl += 1.0;
        }
        return $fl;
    }
    $q = $x / $y;
    return ($q < 0 || ($q == 0 && atan2($q, -1.0) < 0)) ? -0.0 : 0.0;
}

function round_to_php($x, $step)
{
    return round_to_php_floordiv($x + (float)$step / 2, $step) * $step;
}
