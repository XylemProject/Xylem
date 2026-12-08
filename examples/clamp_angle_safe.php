<?php
// xylem:job xylem:math.clamp_angle_safe
// xylem:function clamp_angle_safe_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function clamp_angle_safe_php_pymod($a, $b)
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

function clamp_angle_safe_php($a, $lo, $hi)
{
    if (!(is_finite($a) && is_finite($lo) && is_finite($hi))) {
        return null;
    }
    $span = clamp_angle_safe_php_pymod($hi - $lo, 360);
    $off = clamp_angle_safe_php_pymod($a - $lo, 360);
    if ($off <= $span) {
        return clamp_angle_safe_php_pymod($lo + $off, 360);
    }
    if ($off - $span <= 360 - $off) {
        return clamp_angle_safe_php_pymod($hi, 360);
    }
    return clamp_angle_safe_php_pymod($lo, 360);
}
