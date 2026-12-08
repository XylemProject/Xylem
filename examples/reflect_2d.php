<?php
// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_php

function reflect_2d_php($vx, $vy, $nx, $ny)
{
    $d = $vx * $nx + $vy * $ny;
    return [$vx - 2 * $d * $nx, $vy - 2 * $d * $ny];
}
