<?php
// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_php

function angle_between_3d_php($x1, $y1, $z1, $x2, $y2, $z2)
{
    $cx = $y1 * $z2 - $z1 * $y2;
    $cy = $z1 * $x2 - $x1 * $z2;
    $cz = $x1 * $y2 - $y1 * $x2;
    return atan2(sqrt($cx * $cx + $cy * $cy + $cz * $cz), $x1 * $x2 + $y1 * $y2 + $z1 * $z2);
}
