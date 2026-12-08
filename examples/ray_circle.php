<?php
// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_php

function ray_circle_php($rx, $ry, $rdx, $rdy, $cx, $cy, $cr)
{
    $fx = $rx - $cx;
    $fy = $ry - $cy;
    $c = $fx * $fx + $fy * $fy - $cr * $cr;
    if ($c <= 0) {
        return 0.0;
    }
    $a = $rdx * $rdx + $rdy * $rdy;
    if ($a == 0) {
        return -1.0;
    }
    $b = $fx * $rdx + $fy * $rdy;
    $disc = $b * $b - $a * $c;
    if ($disc < 0) {
        return -1.0;
    }
    $t = (-$b - sqrt($disc)) / $a;
    if ($t < 0) {
        return -1.0;
    }
    return $t;
}
