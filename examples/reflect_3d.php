<?php
// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_php

function reflect_3d_php($vx, $vy, $vz, $nx, $ny, $nz)
{
    $d = $vx * $nx + $vy * $ny + $vz * $nz;
    return [$vx - 2 * $d * $nx, $vy - 2 * $d * $ny, $vz - 2 * $d * $nz];
}
