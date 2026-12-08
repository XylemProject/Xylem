<?php
// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function lerp_angle_php_pymod($a, $b)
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

function lerp_angle_php($a, $b, $t)
{
    $d = lerp_angle_php_pymod($b - $a + M_PI, 2 * M_PI) - M_PI;
    return $a + $d * $t;
}
