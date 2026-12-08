<?php
// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_php

function normalize_2d_php($x, $y)
{
    $length = sqrt($x * $x + $y * $y);
    if ($length == 0) {
        return [0.0, 0.0];
    }
    return [$x / $length, $y / $length];
}
