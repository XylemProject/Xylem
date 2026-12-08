<?php
// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_php

function exp2_safe_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    $r = 2.0 ** $x;
    if (!is_finite($r)) {
        return null;
    }
    return $r;
}
