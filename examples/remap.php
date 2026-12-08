<?php
// xylem:job xylem:math.remap
// xylem:function remap_php

function remap_php($x, $in_min, $in_max, $out_min, $out_max)
{
    return (float)($x - $in_min) / ($in_max - $in_min) * ($out_max - $out_min) + $out_min;
}
