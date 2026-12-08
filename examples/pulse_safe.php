<?php
// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function pulse_safe_php_pymod($a, $b)
{
    if (is_int($a) && is_int($b)) {
        $r = $a % $b;
        if ($r != 0 && (($r < 0) !== ($b < 0))) {
            $r += $b;
        }
        return $r;
    }
    $m = fmod($a, $b);
    if ($m != 0) {
        if (($b < 0) !== ($m < 0)) {
            $m += $b;
        }
    } else {
        $m = $b < 0 ? -0.0 : 0.0;
    }
    return $m;
}

function pulse_safe_php($x, $duty)
{
    if (!(is_finite($x) && is_finite($duty))) {
        return null;
    }
    if ($duty <= 0 || $duty >= 1) {
        return null;
    }
    return pulse_safe_php_pymod($x, 1) < $duty ? 1 : 0;
}
