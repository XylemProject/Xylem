<?php
// xylem:job xylem:math.median3
// xylem:function median3_php

function median3_php($x, $y, $z)
{
    if ($x > $y) {
        $tmp = $x;
        $x = $y;
        $y = $tmp;
    }
    if ($y > $z) {
        $tmp = $y;
        $y = $z;
        $z = $tmp;
    }
    if ($x > $y) {
        $tmp = $x;
        $x = $y;
        $y = $tmp;
    }
    return $y;
}
