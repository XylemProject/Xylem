<?php
// xylem:job xylem:math.max3
// xylem:function max3_php

function max3_php($x, $y, $z)
{
    $m = $x >= $y ? $x : $y;
    return $m >= $z ? $m : $z;
}
