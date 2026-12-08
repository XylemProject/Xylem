<?php
// xylem:job xylem:math.project_3d
// xylem:function project_3d_php

function project_3d_php($vx, $vy, $vz, $ox, $oy, $oz)
{
    $denom = $ox * $ox + $oy * $oy + $oz * $oz;
    if ($denom == 0) {
        return [0.0, 0.0, 0.0];
    }
    // (float): Python's / is true division; PHP int / int can stay int.
    $scale = (float)($vx * $ox + $vy * $oy + $vz * $oz) / $denom;
    return [$scale * $ox, $scale * $oy, $scale * $oz];
}
