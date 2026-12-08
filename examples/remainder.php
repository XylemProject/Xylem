<?php
// xylem:job xylem:math.remainder
// xylem:function remainder_php

// math.remainder: IEEE 754 remainder, CPython's algorithm.
function remainder_php_remainder($x, $y)
{
    $absx = abs((float)$x);
    $absy = abs((float)$y);
    $m = fmod($absx, $absy);
    $c = $absy - $m;
    if ($m < $c) {
        $r = $m;
    } elseif ($m > $c) {
        $r = -$c;
    } else {
        $r = $m - 2.0 * fmod(0.5 * ($absx - $m), $absy);
    }
    return $x < 0 ? -$r : $r;
}

function remainder_php($x, $y)
{
    if (!(is_finite($x) && is_finite($y)) || $y == 0) {
        return null;
    }
    return remainder_php_remainder($x, $y);
}
