<?php
// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_php

function smooth_max_php($a, $b, $k)
{
    if ($k <= 0) {
        return $b > $a ? $b : $a;
    }
    $v = $k - abs($a - $b);
    $h = (float)(0 > $v ? 0 : $v) / $k;
    return ($b > $a ? $b : $a) + $h * $h * $k * 0.25;
}
