<?php
// xylem:job xylem:math.deg_lerp_safe
// xylem:function deg_lerp_safe_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function deg_lerp_safe_php_pymod($a, $b)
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

function deg_lerp_safe_php($a, $b, $t)
{
    if (!(is_finite($a) && is_finite($b) && is_finite($t))) {
        return null;
    }
    $d = deg_lerp_safe_php_pymod($b - $a + 180, 360) - 180;
    return $a + $d * $t;
}
