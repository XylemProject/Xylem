<?php
// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_php

function remap_safe_php($x, $in_min, $in_max, $out_min, $out_max)
{
    if (!(is_finite($x) && is_finite($in_min) && is_finite($in_max) && is_finite($out_min) && is_finite($out_max))) {
        return null;
    }
    if ($in_min == $in_max) {
        return null;
    }
    return $out_min + (float)(($out_max - $out_min) * ($x - $in_min)) / ($in_max - $in_min);
}
