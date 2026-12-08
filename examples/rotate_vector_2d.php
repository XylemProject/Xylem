<?php
// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_php

function rotate_vector_2d_php($vx, $vy, $angle_radians)
{
    $c = cos($angle_radians);
    $s = sin($angle_radians);
    return [$vx * $c - $vy * $s, $vx * $s + $vy * $c];
}
