<?php
// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_php

// Python float floor-mod (a % b): fmod, then shift into b's sign.
function rgb_to_hsv_php_pymod($a, $b)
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

function rgb_to_hsv_php($r, $g, $b)
{
    $high = max($r, $g, $b);
    $low = min($r, $g, $b);
    if ($high == $low) {
        return [0.0, 0.0, $high];
    }
    $d = $high - $low;
    // (float): Python's / is true division; PHP int / int can stay int.
    $s = (float)$d / $high;
    if ($high == $r) {
        $h = rgb_to_hsv_php_pymod((float)($g - $b) / $d, 6.0);
    } elseif ($high == $g) {
        $h = (float)($b - $r) / $d + 2.0;
    } else {
        $h = (float)($r - $g) / $d + 4.0;
    }
    return [$h / 6.0, $s, $high];
}
