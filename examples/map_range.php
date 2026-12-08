<?php
// xylem:job xylem:math.map_range
// xylem:function map_range_php

function map_range_php($value, $in_min, $in_max, $out_min, $out_max)
{
    if ($in_max == $in_min) {
        return $out_min;
    }
    $t = (float)($value - $in_min) / ($in_max - $in_min);
    return $out_min + ($out_max - $out_min) * $t;
}
