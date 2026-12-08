<?php
// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_php

function approx_equal_php($x, $y, $eps)
{
    if (!(is_finite($x) && is_finite($y) && is_finite($eps)) || $eps < 0) {
        return null;
    }
    return abs($x - $y) <= $eps;
}
