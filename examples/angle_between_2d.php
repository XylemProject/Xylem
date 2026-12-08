<?php
// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_php

function angle_between_2d_php($x1, $y1, $x2, $y2)
{
    return atan2(abs($x1 * $y2 - $y1 * $x2), $x1 * $x2 + $y1 * $y2);
}
