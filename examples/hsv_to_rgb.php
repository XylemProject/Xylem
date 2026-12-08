<?php
// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_php

// Python float floor-mod (a % b): fmod, then shift into b's sign.
function hsv_to_rgb_php_pymod($a, $b)
{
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

function hsv_to_rgb_php($h, $s, $v)
{
    if ($s == 0) {
        return [$v, $v, $v];
    }
    $h = hsv_to_rgb_php_pymod($h, 1.0) * 6.0;
    $i = floor($h);
    $f = $h - $i;
    $p = $v * (1.0 - $s);
    $q = $v * (1.0 - $s * $f);
    $t = $v * (1.0 - $s * (1.0 - $f));
    if ($i == 0) {
        return [$v, $t, $p];
    }
    if ($i == 1) {
        return [$q, $v, $p];
    }
    if ($i == 2) {
        return [$p, $v, $t];
    }
    if ($i == 3) {
        return [$p, $q, $v];
    }
    if ($i == 4) {
        return [$t, $p, $v];
    }
    return [$v, $p, $q];
}
