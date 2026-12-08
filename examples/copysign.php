<?php
// xylem:job xylem:math.copysign
// xylem:function copysign_php

function copysign_php($x, $y)
{
    if (!(is_finite($x) && is_finite($y))) {
        return null;
    }
    if ($y < 0) {
        return -abs($x);
    }
    return abs($x);
}
