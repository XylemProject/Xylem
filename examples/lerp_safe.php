<?php
// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_php

function lerp_safe_php($start, $end, $t)
{
    if (!(is_finite($start) && is_finite($end) && is_finite($t))) {
        return null;
    }
    return $start + ($end - $start) * $t;
}
