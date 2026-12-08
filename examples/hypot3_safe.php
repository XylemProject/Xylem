<?php
// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_php

function hypot3_safe_php($a, $b, $c)
{
    if (is_null($a) || is_null($b) || is_null($c)) {
        return null;
    }
    if (!(is_finite($a) && is_finite($b) && is_finite($c))) {
        return null;
    }
    return sqrt($a * $a + $b * $b + $c * $c);
}
