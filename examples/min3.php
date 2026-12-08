<?php
// xylem:job xylem:math.min3
// xylem:function min3_php

function min3_php($x, $y, $z)
{
    $m = $x <= $y ? $x : $y;
    return $m <= $z ? $m : $z;
}
