<?php
// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_php

function inverse_lerp_safe_php($a, $b, $x)
{
    if (!(is_finite($a) && is_finite($b) && is_finite($x))) {
        return null;
    }
    if ($a == $b) {
        return null;
    }
    return (float)($x - $a) / ($b - $a);
}
