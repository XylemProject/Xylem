<?php
// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_php

function hypot_deg_php($a, $b)
{
    $h = hypot($a, $b);
    if ($h == 0) {
        return null;
    }
    return asin((float)$a / $h) * (180.0 / M_PI);
}
