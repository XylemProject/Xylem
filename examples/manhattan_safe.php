<?php
// xylem:job xylem:math.manhattan_safe
// xylem:function manhattan_safe_php

function manhattan_safe_php($x1, $y1, $x2, $y2)
{
    if (is_null($x1) || is_null($y1) || is_null($x2) || is_null($y2)) {
        return null;
    }
    if (!(is_finite($x1) && is_finite($y1) && is_finite($x2) && is_finite($y2))) {
        return null;
    }
    return abs($x2 - $x1) + abs($y2 - $y1);
}
