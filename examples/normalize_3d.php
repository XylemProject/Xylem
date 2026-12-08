<?php
// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_php

function normalize_3d_php($x, $y, $z)
{
    $length = sqrt($x * $x + $y * $y + $z * $z);
    if ($length == 0) {
        return [0.0, 0.0, 0.0];
    }
    return [$x / $length, $y / $length, $z / $length];
}
