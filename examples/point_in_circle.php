<?php
// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_php

function point_in_circle_php($px, $py, $cx, $cy, $cr)
{
    $dx = $px - $cx;
    $dy = $py - $cy;
    return $dx * $dx + $dy * $dy <= $cr * $cr;
}
