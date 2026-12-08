<?php
// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_php

function atan2_deg_php($y, $x)
{
    $r = atan2($y, $x) * (180.0 / M_PI);
    if ($r <= -180) {
        $r += 360;
    }
    return $r;
}
