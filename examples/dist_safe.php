<?php
// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_php

function dist_safe_php($x1, $y1, $x2, $y2)
{
    if (is_null($x1) || is_null($y1) || is_null($x2) || is_null($y2)) {
        return null;
    }
    if (!(is_finite($x1) && is_finite($y1) && is_finite($x2) && is_finite($y2))) {
        return null;
    }
    return hypot($x2 - $x1, $y2 - $y1);
}
