<?php
// xylem:job xylem:math.project_2d
// xylem:function project_2d_php

function project_2d_php($vx, $vy, $ox, $oy)
{
    $denom = $ox * $ox + $oy * $oy;
    if ($denom == 0) {
        return [0.0, 0.0];
    }
    // (float): Python's / is true division; PHP int / int can stay int.
    $scale = (float)($vx * $ox + $vy * $oy) / $denom;
    return [$scale * $ox, $scale * $oy];
}
