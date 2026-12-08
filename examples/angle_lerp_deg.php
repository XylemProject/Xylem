<?php
// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function angle_lerp_deg_php_pymod($a, $b)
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

function angle_lerp_deg_php($a, $b, $t)
{
    $diff = angle_lerp_deg_php_pymod($b - $a + 180, 360) - 180;
    return angle_lerp_deg_php_pymod($a + $diff * $t, 360);
}
