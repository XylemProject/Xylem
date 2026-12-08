<?php
// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_php

function gain_safe_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    return $x < 0.5 ? 0.5 * (2 * $x) ** 0.5 : 1 - 0.5 * (2 * (1 - $x)) ** 0.5;
}
