<?php
// xylem:job xylem:math.trunc
// xylem:function trunc_php

// Python a // b: floored int division for two ints; CPython's float algorithm otherwise.
function trunc_php_floordiv($a, $b)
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

function trunc_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    if ($x >= 0) {
        return trunc_php_floordiv($x, 1);
    }
    return -(trunc_php_floordiv(-$x, 1));
}
