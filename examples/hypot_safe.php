<?php
// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_php

function hypot_safe_php($a, $b)
{
    if (is_null($a) || is_null($b)) {
        return null;
    }
    if (!(is_finite($a) && is_finite($b))) {
        return null;
    }
    return hypot($a, $b);
}
