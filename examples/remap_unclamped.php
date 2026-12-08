<?php
// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_php

function remap_unclamped_php($x, $in_min, $in_max, $out_min, $out_max)
{
    if ($in_min == $in_max) {
        return null;
    }
    return $out_min + (float)(($out_max - $out_min) * ($x - $in_min)) / ($in_max - $in_min);
}
