<?php
// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function tan_deg_php_pymod($a, $b)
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

function tan_deg_php($d)
{
    if (tan_deg_php_pymod($d, 180) == 90) {
        return null;
    }
    return tan($d * (M_PI / 180.0));
}
