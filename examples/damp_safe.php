<?php
// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_php

function damp_safe_php($current, $target, $rate, $dt)
{
    if (!(is_finite($current) && is_finite($target) && is_finite($rate) && is_finite($dt))) {
        return null;
    }
    if ($dt <= 0) {
        return null;
    }
    return $current + ($target - $current) * (1 - exp(-$rate * $dt));
}
