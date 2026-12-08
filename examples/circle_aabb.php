<?php
// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_php

function circle_aabb_php($cx, $cy, $cr, $ax, $ay, $aw, $ah)
{
    $nearest_x = min(max($cx, $ax), $ax + $aw);
    $nearest_y = min(max($cy, $ay), $ay + $ah);
    $dx = $cx - $nearest_x;
    $dy = $cy - $nearest_y;
    return $dx * $dx + $dy * $dy <= $cr * $cr;
}
