<?php
// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_php

function exp10_safe_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    $r = 10.0 ** $x;
    if (!is_finite($r)) {
        return null;
    }
    return $r;
}
